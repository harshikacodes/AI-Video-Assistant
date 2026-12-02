import yt_dlp
import ffmpeg
from pathlib import Path

url = "https://youtu.be/0CmtDk-joT4?si=nB3MknkzstK4z_0l"

output_dir = Path("downloads")
output_dir.mkdir(exist_ok=True)

# yt_dlp configuration
options = {
    "format": "bestaudio/best",
    "outtmpl": str(output_dir / "audio.%(ext)s"),
    "noplaylist": True,
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "wav",
        }
    ],
    "postprocessor_args": [
        "-ac", "1",       # Mono audio
        "-ar", "16000",   # 16 kHz sample rate
        "-c:a", "pcm_s16le",  # 16-bit PCM
    ],
}

with yt_dlp.YoutubeDL(options) as ydl:
    ydl.download([url])

print("Audio downloaded")