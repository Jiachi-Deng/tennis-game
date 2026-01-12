import os
import sys
import subprocess
import argparse
from pathlib import Path

def get_caption(url, output_dir="raw_captions"):
    """
    Given a YouTube URL, retrieves the best available caption file (SRT format).
    Priority: Official English -> Auto-generated English -> Whisper Transcription.
    """
    os.makedirs(output_dir, exist_ok=True)
    video_id = url.split("v=")[-1].split("&")[0]
    output_prefix = os.path.join(output_dir, video_id)
    
    print(f"🎯 Target: {url} (ID: {video_id})")

    # Get absolute path to local ffmpeg
    ffmpeg_path = os.path.abspath("./ffmpeg")
    
    # 1. Try downloading official/auto subs using yt-dlp
    print("⬇️ Attempting to download existing captions...")
    try:
        # Use sys.executable -m yt_dlp to ensure we use the installed module
        # even if yt-dlp binary is not in PATH
        subprocess.run([
            sys.executable, "-m", "yt_dlp",
            "--ffmpeg-location", ffmpeg_path,
            "--write-sub", "--write-auto-sub", 
            "--sub-lang", "en", 
            "--convert-subs", "srt", 
            "--skip-download",
            "-o", output_prefix,
            url
        ], check=True, stdout=subprocess.DEVNULL)
        
        # Check if file exists
        potential_files = [f for f in os.listdir(output_dir) if f.startswith(video_id) and f.endswith(".srt")]
        if potential_files:
            print(f"✅ Found existing caption: {potential_files[0]}")
            return os.path.join(output_dir, potential_files[0])
            
    except subprocess.CalledProcessError:
        print("⚠️ yt-dlp caption download failed. Falling back to Whisper.")

    # 2. Fallback: Whisper Transcription
    print("🤖 No caption found. Starting Whisper transcription...")
    
    # 2.1 Download Audio
    audio_file = output_prefix + ".mp3"
    try:
        subprocess.run([
            sys.executable, "-m", "yt_dlp",
            "--ffmpeg-location", ffmpeg_path,
            "-f", "ba", "-x", "--audio-format", "mp3",
            "-o", output_prefix + ".%(ext)s",
            url
        ], check=True, stdout=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        print("❌ Failed to download audio for Whisper.")
        return None

    # 2.2 Run Whisper
    try:
        import whisper
        from whisper.utils import get_writer
        
        print("   Loading Whisper model (base)...")
        model = whisper.load_model("base") # 'base' is fast and good enough for clear English
        
        print("   Transcribing...")
        result = model.transcribe(audio_file)
        
        # Save as SRT
        writer = get_writer("srt", output_dir)
        writer(result, audio_file)
        
        srt_file = output_prefix + ".srt"
        print(f"✅ Whisper transcription complete: {srt_file}")
        
        # Cleanup audio
        if os.path.exists(audio_file):
            os.remove(audio_file)
            
        return srt_file

    except ImportError:
        print("❌ Whisper not installed. Please run: pip install openai-whisper")
    except Exception as e:
        print(f"❌ Whisper error: {str(e)}")
        
    return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Get captioned SRT from YouTube URL")
    parser.add_argument("url", help="YouTube Video URL")
    args = parser.parse_args()
    
    get_caption(args.url)
