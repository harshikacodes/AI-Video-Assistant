from utils.audio import get_audio
from core.transcriber import transcribe_audio, format_transcript

path = get_audio("downloads/Procrastination.wav")
print(type(path), path)

out = transcribe_audio(path)
print(out["language"])
print(format_transcript(out["segments"]))