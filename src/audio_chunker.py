from pydub import AudioSegment
import os

class AudioChunker:
    def __init__(self, chunk_length_ms=10*60*1000): # 10 minutes
        self.chunk_length_ms = chunk_length_ms

    def chunk_audio(self, filepath):
        print(f"Slicing audio file: {filepath} into chunks...")
        if not os.path.exists(filepath):
            print("File not found.")
            return []
            
        # Handle mock files gracefully
        if os.path.getsize(filepath) < 1000:
            print("Mock small file detected. No chunking needed.")
            return [filepath]
            
        try:
            audio = AudioSegment.from_mp3(filepath)
            chunks = []
            
            for i in range(0, len(audio), self.chunk_length_ms):
                chunk = audio[i:i + self.chunk_length_ms]
                chunk_name = f"chunk_{i//self.chunk_length_ms}.mp3"
                chunk.export(chunk_name, format="mp3")
                chunks.append(chunk_name)
                print(f"Exported {chunk_name}")
                
            return chunks
        except Exception as e:
            print(f"Error slicing audio (Ensure ffmpeg is installed): {e}")
            return []
