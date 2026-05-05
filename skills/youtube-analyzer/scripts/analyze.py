import sys
import urllib.request
import re
import json
try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    YouTubeTranscriptApi = None

def extract_video_id(url):
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11}).*", url)
    if match:
        return match.group(1)
    return None

def format_time(seconds):
    start = int(seconds)
    mins, secs = divmod(start, 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"[{hours:02d}:{mins:02d}:{secs:02d}]"
    return f"[{mins:02d}:{secs:02d}]"

def analyze_video(url):
    video_id = extract_video_id(url)
    if not video_id:
        print("Could not extract video ID from URL.")
        return

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req).read().decode("utf-8")
        
        # Extract metadata
        title_match = re.search(r"<title>(.*?)</title>", html)
        title = title_match.group(1).replace(" - YouTube", "") if title_match else "Unknown Title"
        
        author_match = re.search(r"\"author\":\"(.*?)\"", html)
        author = author_match.group(1) if author_match else "Unknown Author"

        view_match = re.search(r"\"viewCount\":\"(\d+)\"", html)
        views = view_match.group(1) if view_match else "Unknown"
        
        # Extract description
        desc = ""
        match = re.search(r"\"shortDescription\":\"(.*?)\",\"isCrawlable\"", html)
        if match:
            desc_raw = match.group(1).encode("utf-8").decode("unicode_escape")
            desc = bytes(desc_raw, "utf-8").decode("unicode_escape")
        else:
            meta_match = re.search(r"<meta name=\"description\" content=\"(.*?)\">", html)
            if meta_match:
                desc = meta_match.group(1)

        print(f"TITLE:   {title}")
        print(f"CHANNEL: {author}")
        print(f"VIEWS:   {views}\n")

        print("=== DESCRIPTION ===")
        print(desc if desc else "No description found.")
        print("===================\n")
        
        print("=== TRANSCRIPT ===")
        if YouTubeTranscriptApi:
            try:
                transcript_list = YouTubeTranscriptApi().list(video_id)
                # Try finding english or standard transcripts
                try:
                    transcript = transcript_list.find_transcript(['en', 'en-US', 'en-GB'])
                except:
                    # Fallback to the first available transcript
                    transcript = next(iter(transcript_list))
                
                print(f"Language: {transcript.language} ({transcript.language_code})")
                print("-" * 20)
                
                transcript_data = transcript.fetch()
                for snippet in transcript_data:
                    # Handle both dictionary and object formats for flexibility
                    start = getattr(snippet, 'start', None)
                    if start is None and isinstance(snippet, dict):
                        start = snippet.get('start', 0)
                        
                    text = getattr(snippet, 'text', None)
                    if text is None and isinstance(snippet, dict):
                        text = snippet.get('text', '')
                        
                    time_str = format_time(start)
                    text = text.replace('\n', ' ')
                    print(f"{time_str} {text}")
                    
            except Exception as e:
                print(f"Could not fetch transcript: {e}")
        else:
            print(f"youtube-transcript-api not installed in this Python environment ({sys.executable}).")
            print(f"To enable transcripts, please run the following command:")
            print(f"    {sys.executable} -m pip install youtube-transcript-api")
            
    except Exception as e:
        print(f"Error analyzing {url}: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyze_video(sys.argv[1])
    else:
        print("Usage: python3 analyze.py <youtube_url>")