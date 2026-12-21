import whisper

model = whisper.load_model("base")

def transcribe_audio(audio_path):
    result = model.transcribe(str(audio_path), fp16=False) # fp16=False -> removes CPU warnings
    return {
        "text": result["text"].strip(),
        "segments": result["segments"],
        "language": result["language"]
    }