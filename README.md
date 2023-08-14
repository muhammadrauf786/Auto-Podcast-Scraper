# Auto Podcast Scraper

An Audio Processing pipeline that automatically monitors a podcast RSS feed. When a new episode drops, it downloads the MP3, chunks it safely, transcribes it using OpenAI's Whisper API, and generates marketing-ready show notes and a Twitter thread via LLM.

## Features
- **RSS Extraction:** Parses standard Apple/Spotify podcast XML feeds for `.mp3` enclosures.
- **Audio Slicing:** Uses `pydub` to slice large audio files into 10-minute chunks to bypass the 25MB Whisper API limit.
- **Whisper Transcription:** Converts audio chunks into highly accurate text.
- **Marketing Synthesis:** Automatically writes SEO-friendly show notes, timestamps, and social media content.

## System Requirements
- **FFmpeg is REQUIRED.** You must install FFmpeg on your host machine to slice MP3s with `pydub`.
  - Windows: `choco install ffmpeg`
  - Mac: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.transcript_ai --rss "https://feeds.megaphone.fm/my-podcast"
```
