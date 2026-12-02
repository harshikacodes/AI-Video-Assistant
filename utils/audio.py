import yt_dlp
import ffmpeg
from pathlib import Path

def download_youtube_audio(url: str, output_dir: str = "downloads"):
    output_dir = Path(output_dir) #convert folder name into a Path Obj
    # `parents=True` also creates missing parent folder 
    # `exist_ok=True` prevents an error if the folder already exists.
    output_dir.mkdir(parents=True, exist_ok=True) 

    # yt_dlp configuration
    options = {
        "format": "bestaudio/best",
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "0"
            }
        ],
        "postprocessor_args": [
            "-ac", "1",       # Mono audio
            "-ar", "16000",   # 16 kHz sample rate
            "-c:a", "pcm_s16le",  # 16-bit PCM
        ],
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        final_path = ydl.prepare_filename(info)
        final_path = str(Path(final_path).with_suffix(".wav"))

    return final_path

url = "https://youtu.be/0CmtDk-joT4?si=nB3MknkzstK4z_0l"
file_path = download_youtube_audio(url)

print("FInal Path:", file_path)