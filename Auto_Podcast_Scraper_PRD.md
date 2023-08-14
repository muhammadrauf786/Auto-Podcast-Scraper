# Product Requirements Document (PRD)

**Project Title:** Auto Podcast Scraper
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Audio Editors, Content Creators.

## 1. Executive Summary & Objective
Podcasts often lack searchable transcripts. The "Auto Podcast Scraper" automatically monitors an Apple Podcasts or Spotify RSS feed. When a new episode drops, it downloads the `.mp3`, passes it to OpenAI's Whisper API for transcription, and uses an LLM to generate show notes, timestamps, and a Twitter thread summarizing the episode.

## 2. Core Features & Capabilities
- **RSS Audio Extraction:** Parses XML feeds to find the direct `.mp3` enclosure URLs.
- **Audio Chunking:** Whisper API has a 25MB file size limit. The script uses `pydub` to slice a 100MB podcast into 10-minute chunks for processing.
- **Marketing Generation:** AI reads the massive transcript and generates SEO-friendly show notes.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Audio Processing Pipeline.
- **Dependencies:** `feedparser`, `pydub`, `openai`, `requests`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Auto_Podcast_Scraper/
├── Auto_Podcast_Scraper_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── feed_monitor.py
│   ├── audio_chunker.py
│   └── transcript_ai.py
└── tests/
    ├── __init__.py
    └── test_podcast.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Content Automation" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Auto Podcast Scraper`.
  - **Commit 2:** Message: `Add RSS feed parser and pydub audio chunking`.
  - **Commit 3:** Message: `Integrate Whisper transcription and LLM show notes generation`.

## 5. Security & Edge Cases
- **FFmpeg Requirement:** `pydub` requires `ffmpeg` to be installed on the host machine to process MP3 files. The README must explicitly list `ffmpeg` as a system dependency, otherwise the script will crash on audio slicing.
