from core.transcriber import transcribe_audio

out = transcribe_audio("downloads/Procrastination.wav")
print(out["language"])
print(out["text"][:200])