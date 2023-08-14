import os
import argparse
from openai import OpenAI
from dotenv import load_dotenv
from src.feed_monitor import FeedMonitor
from src.audio_chunker import AudioChunker

load_dotenv()

class TranscriptAI:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def transcribe(self, chunk_paths):
        if not self.client.api_key:
            return "Mock Transcript: We discussed AI, startups, and marketing automation."
            
        full_transcript = ""
        for cp in chunk_paths:
            print(f"Transcribing {cp} via Whisper API...")
            try:
                with open(cp, "rb") as audio_file:
                    # NOTE: Whisper transcription is relatively expensive and slow
                    # Mocking actual API call if file is clearly a mock
                    if os.path.getsize(cp) < 1000:
                        full_transcript += " Mock transcript slice. "
                        continue
                        
                    transcript = self.client.audio.transcriptions.create(
                        model="whisper-1", 
                        file=audio_file
                    )
                    full_transcript += transcript.text + " "
            except Exception as e:
                print(f"Transcription error: {e}")
        return full_transcript.strip()

    def generate_show_notes(self, title, transcript):
        if not self.client.api_key:
            return "Mock Show Notes: AI is cool."
            
        prompt = f"""
        You are a podcast producer. Based on the following transcript for the episode "{title}",
        generate SEO-friendly show notes. Include:
        - A catchy summary
        - 3-5 main bullet points
        - A Twitter thread (3 tweets) summarizing the best parts.
        
        Transcript:
        {transcript[:15000]} # Truncated to avoid massive token costs
        """
        
        try:
            print("Generating show notes via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo-16k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating notes: {e}"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rss", type=str, required=True, help="RSS Feed URL")
    args = parser.parse_args()

    monitor = FeedMonitor()
    episode = monitor.get_latest_episode(args.rss)
    
    if not episode:
        return
        
    audio_path = monitor.download_audio(episode['url'])
    if not audio_path:
        return
        
    chunker = AudioChunker()
    chunks = chunker.chunk_audio(audio_path)
    
    ai = TranscriptAI()
    transcript = ai.transcribe(chunks)
    
    notes = ai.generate_show_notes(episode['title'], transcript)
    
    output_file = "SHOW_NOTES.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# Show Notes: {episode['title']}\n\n{notes}")
        
    print(f"\nCompleted! Show notes saved to {output_file}")

if __name__ == "__main__":
    main()
