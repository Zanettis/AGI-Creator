import os, json
from pathlib import Path
from moviepy import VideoFileClip
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()
base_path = Path("Videos")
results = {}

for folder in base_path.iterdir():
    if folder.is_dir():
        transcriptions = []
        for video_path in folder.glob("*.mp4"):
            # Extrair áudio temporário
            temp_audio = "temp.mp3"
            VideoFileClip(str(video_path)).audio.write_audiofile(temp_audio, logger=None)
            
            # Transcrever
            with open(temp_audio, "rb") as file:
                translation = client.audio.transcriptions.create(
                    file=(temp_audio, file.read()),
                    model="whisper-large-v3",
                )
                transcriptions.append({"video": video_path.name, "text": translation.text})
            os.remove(temp_audio)
        
        # Salvar JSON com nome da pasta
        with open(f"{folder.name}.json", "w", encoding="utf-8") as f:
            json.dump(transcriptions, f, indent=4, ensure_ascii=False)
