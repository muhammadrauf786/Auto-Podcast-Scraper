# Auto Podcast Scraper: Podcast Transcription Sketch

A Python sketch: parse a podcast RSS feed, download the first episode MP3, slice it into ten minute chunks, transcribe with Whisper, and generate show notes with a language model.

Write-up with honest limits: https://muhammadrauf.com/auto-podcast-scraper-podcast-transcription/

## Honest scope first

This is a podcast transcription sketch, not a publishing assistant yet. The three stage shape is useful. Episode memory, safe fetching, measured slicing, timestamps, and a saved transcript need building.

- Nothing monitors the feed: one manual run, first entry assumed newest, no schedule, no processed episode store. A second run reprocesses and repays for the same episode. Two new episodes in a week means the older one is skipped.
- Enclosure detection accepts audio/mpeg or an address ending in .mp3 only. Signed addresses with query strings and m4a, aac, opus, or wav episodes are missed. Feed parsing has no timeout, success check, or identified user agent, and a missing title can crash the run.
- Download has no timeout, status check, content type check, size cap, resume, or hash. An error page can be saved as audio. The episode file name is fixed and overwritten.
- Any audio address containing example.com or mock writes fifteen bytes of invented audio. Files under 1000 bytes pass through slicing, become invented mock transcript slices even with a real key, and show notes generated from them are saved under the real episode title with no sample label.
- Ten minute chunks do not guarantee a file under the transcription size limit, and chunk size is never measured after export. Cuts land mid word with no silence detection or overlap. The whole episode is decoded into memory, chunk names are fixed in the working directory, and nothing cleans up. Only MP3 input is decoded. FFmpeg is required by pydub.
- Transcription asks for plain text only: no timestamps despite the original promise, no speaker labels, language, or vocabulary hints. A failed chunk is skipped, leaving a silent hole. No retries, cost estimate, or success record.
- The transcript is never saved, although searchable transcripts are the stated problem. Only notes are written, to one fixed file every run overwrites, with no episode date, identifier, source, or model record.
- Notes are generated from only the first 15000 transcript characters, so a long episode is summarised from its opening with no warning. Model name is hardcoded and old, temperature favours variety, replies are unchecked for invented quotes, links, or timestamps, and episode text is untrusted prompt input. The social thread is unparsed inside the same output.
- Empty audio, failed slicing, or empty transcript still produce a notes file and a completion message. Main returns exit code zero on failure paths.
- The no key mock fallbacks are labelled in text, but client construction happens before the key check, so it can raise first with a current SDK.
- Transcript and republication rights, feed terms, and copyright are never checked. Settle rights before automating someone else's podcast.
- The old README setup block contained a credential shaped value. It has been removed; if it was ever real, revoke and rotate it.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly.

## What is in the code

- Feed monitor: feedparser entry and MP3 enclosure lookup, streamed download, mock substring writes invented audio.
- Audio chunker: pydub ten minute slicing, small file mock pass through.
- Transcript module: Whisper plain text per chunk, notes prompt over the first 15000 characters, one notes file output.

## Installation

FFmpeg is required on the host for pydub MP3 slicing.

```bash
git clone https://github.com/muhammadrauf786/Auto-Podcast-Scraper.git
cd Auto-Podcast-Scraper
pip install -r requirements.txt
python -m src.transcript_ai --rss "https://feeds.example.com/my-podcast"
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

No environment example or boot time validation is committed. Use placeholders only in documentation, never a real secret or key.

## Testing

One test file asserts only that the feed monitor object exists. Before real use, add tests with a fixture feed, signed and m4a enclosures, a second run processing nothing, a failed chunk stopping the pipeline, mock labelling, and a long episode whose ending appears in the notes. Pytest must be added to requirements first.

Dependencies, podcast feeds, audio files, and the models were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Episode memory: scheduled polling, feed identifier keys, processed store with dates and cost, every entry considered, publication date ordering.
2. Safe fetching: real host formats and signed addresses, status, content type, size, hash, source record, rights and feed terms check.
3. Measured slicing: export and measure against the size limit, pause boundaries with overlap, episode specific names, deliberate cleanup.
4. Publishing grade transcription: timestamped segments offset to episode time, speakers, language and vocabulary hints, retries, hard failure on a missing chunk, transcript saved.
5. Whole episode notes: section summaries combined, quotes and claims checked against transcript, separate dated outputs with metadata.
6. Sample data only behind a demo flag, labelled in console, transcript, and notes, never under a real episode title.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample audio and transcript text must stay labelled, and the transcript must remain a saved output.

## License

MIT, see [LICENSE](LICENSE).
