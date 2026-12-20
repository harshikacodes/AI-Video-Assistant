import whisper
from pathlib import Path

audio = Path(__file__).resolve().parent.parent / "downloads" / "Procrastination.wav"
model = whisper.load_model("base")
result = model.transcribe(str(audio), fp16=False)
print(result["text"])