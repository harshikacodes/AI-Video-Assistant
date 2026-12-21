from core.transcriber import model

result = model.transcribe("downloads/Procrastination.wav", fp16=False)

print(result.keys())
print(result["language"])
print(type(result["segments"]), len(result["segments"]))
print(result["segments"][0])