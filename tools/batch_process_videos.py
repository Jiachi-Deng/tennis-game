
import os
import subprocess

def extract_frames():
    base_dir = "assets"
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)

    for i in range(1, 9):
        video_file = f"kling_{i:02d}.mp4"
        output_dir = f"{base_dir}/frames_{i:02d}"
        
        if not os.path.exists(video_file):
            print(f"Warning: {video_file} not found, skipping.")
            continue
            
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        print(f"Processing {video_file} into {output_dir}...")
        
        # ffmpeg command
        # fps=15, scale=1280:-1 (width 1280, height auto), q:v 50 (quality)
        cmd = [
            "./ffmpeg", 
            "-i", video_file,
            "-vf", "fps=15,scale=1280:-1",
            "-c:v", "libwebp",
            "-q:v", "50",
            f"{output_dir}/frame_%04d.webp",
            "-y" # overwrite
        ]
        
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Done: {video_file}")
        except subprocess.CalledProcessError as e:
            print(f"Error processing {video_file}: {e}")

if __name__ == "__main__":
    extract_frames()
