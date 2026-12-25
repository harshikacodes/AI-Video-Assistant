from core.analyzer import analyze_meeting
from core.transcriber import transcribe_audio

out = transcribe_audio("downloads/Procrastination.wav")
result = analyze_meeting(out["text"])
print(result.model_dump_json(indent=2))