import whisper
from functools import lru_cache

@lru_cache(maxsize=1)
def get_model():
    return whisper.load_model("base")

def transcribe_audio(audio_path):
    result = get_model().transcribe(str(audio_path), fp16=False) # fp16=False -> removes CPU warnings
    return {
        "text": result["text"].strip(),
        "segments": result["segments"],
        "language": result["language"]
    }

def format_time(seconds):
    hours, left = divmod(int(seconds), 3600)
    minutes, secs = divmod(left, 60)
    return f"{hours:02}:{minutes:02}:{secs:02}"

def format_transcript(segments):
    lines=[]
    for seg in segments:
        lines.append(f"[{format_time(seg['start'])}] {seg['text'].strip()}")

    return "\n".join(lines)
