---
name: youtube-analyzer
description: Extracts YouTube video metadata, full description, and exact timestamped transcripts for deep AI analysis.
---

# YouTube Analyzer Skill

You are equipped with a robust, generic YouTube analyzer skill. This allows you to deeply analyze YouTube videos without relying on headless browsers or complex setups. It functions similarly to popular skills like `youtube-transcript-mcp` or `youtube-skills`.

## Capabilities
1. **Metadata Extraction:** Grabs the precise Title, Channel Name, and View Count.
2. **Full Description:** Pulls the complete, un-truncated video description, useful for extracting links, chapters, or context.
3. **Timestamped Transcript:** Uses the internal YouTube API to pull the full transcript of what was spoken in the video, complete with timestamps. This is perfect for LLM summarization, extracting quotes, or finding specific information.

## Usage

To use this skill, run the included Python script with the target YouTube URL:

```bash
python3 ~/.config/opencode/skills/youtube-analyzer/scripts/analyze.py "https://www.youtube.com/watch?v=..."
```

The script will output the video's metadata, full description, and the transcript text formatted with timestamps `[MM:SS]`. Use this tool whenever the user provides a YouTube link or asks you to summarize/extract info from a video.