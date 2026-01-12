
import os
import subprocess

def extract_remaining_frames():
    base_dir = "assets"
    
    # Process 07 and 08
    for i in range(7, 9):
        video_file = f"kling_{i:02d}.mp4"
        output_dir = f"{base_dir}/frames_{i:02d}"
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        print(f"Processing {video_file} into {output_dir}...")
        
        cmd = [
            "./ffmpeg", 
            "-i", video_file,
            "-vf", "fps=15,scale=1280:-1",
            "-c:v", "libwebp",
            "-q:v", "50",
            f"{output_dir}/frame_%04d.webp",
            "-y"
        ]
        
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Done: {video_file}")
        except subprocess.CalledProcessError as e:
            print(f"Error processing {video_file}: {e}")

if __name__ == "__main__":
    extract_remaining_frames()
