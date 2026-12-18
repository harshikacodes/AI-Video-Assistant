import yt_dlp
from pathlib import Path
import subprocess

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

def extract_audio_from_file(path: str) -> str:
    input_path = Path(path)

    # check input file exists
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    output_path = input_path.with_suffix(".wav")

    command = [
        "ffmpeg",
        "-i", str(input_path),   # Input video file
        "-vn",                   # Ignore the video stream
        "-ac", "1",              # Convert audio to mono
        "-ar", "16000",          # Set sample rate to 16 kHz
        "-c:a", "pcm_s16le",     # Use 16-bit PCM WAV encoding
        "-y",                    # Overwrite output if it already exists
        str(output_path),        # Output WAV file
    ]

    # Execute FFmpeg and wait for it to finish.
    # check=True raises an error if FFmpeg fails.
    subprocess.run(command, check=True)
    return str(output_path)

def get_audio(source: str) -> str:
    """Take a URL or a local file path, return the path to a WAV file."""

    if source.startswith("http"):
        return download_youtube_audio(source)
    return extract_audio_from_file(source)

if __name__ == "__main__":
    source = input("Enter a youtube URL or file path: ").strip().strip('"')

url = "https://youtu.be/0CmtDk-joT4?si=nB3MknkzstK4z_0l"
file_path = download_youtube_audio(url)

print("FInal Path:", file_path)

video_path = r"downloads\video.mp4"
wav_path = extract_audio_from_file(video_path)

print("Audio save to:", wav_path)