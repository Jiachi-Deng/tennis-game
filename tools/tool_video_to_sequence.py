import os
import json
import subprocess
import argparse
from pathlib import Path

def process_video(video_path, output_dir, fps=15, width=720, quality=80):
    """
    将视频转换为纯净的 WebP 序列，并生成包含事件接口的 Manifest。
    """
    video_name = Path(video_path).stem
    target_dir = os.path.join(output_dir, video_name)
    os.makedirs(target_dir, exist_ok=True)
    
    print(f"🚀 Processing: {video_name}")
    print(f"📂 Output: {target_dir}")

    # 1. 转换为 WebP 序列 (无音频)
    print(f"   🎞️ Extracting frames ({fps} fps)...")
    frame_pattern = os.path.join(target_dir, "frame_%03d.webp")
    
    subprocess.run([
        "ffmpeg", "-y", "-i", video_path,
        "-vf", f"fps={fps},scale={width}:-1",
        "-q:v", str(quality),
        "-an", # 移除音频
        frame_pattern
    ], check=True)

    # 2. 统计帧数
    frames = sorted([f for f in os.listdir(target_dir) if f.endswith(".webp")])
    frame_count = len(frames)
    
    # 3. 生成 Manifest (适配组合拳策略)
    manifest = {
        "id": video_name,
        "meta": {
            "fps": fps,
            "total_frames": frame_count,
            "width": width,
            "duration_sec": frame_count / fps
        },
        "assets": {
            "frames_pattern": "frame_%03d.webp",
            "sfx_pack": "default_tennis_sfx" # 前端据此加载 impact.mp3, whoosh.mp3
        },
        # 关键事件：由 Gemini 分析后填入。
        # 前端逻辑：当 current_frame == frame_index 时，触发 effect
        "events": {
            "hit_point": { 
                "frame_index": -1,  # 待填
                "action": ["haptic_heavy", "play_impact_sound"] 
            },
            "backswing_top": {
                "frame_index": -1, # 待填
                "action": ["haptic_light"]
            }
        }
    }
    
    with open(os.path.join(target_dir, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
        
    print(f"✅ Done! Generated {frame_count} frames. Ready for haptic mapping.\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert video to scrubbable WebP sequence (Silent)")
    parser.add_argument("videos", nargs="+", help="Input video files")
    parser.add_argument("--fps", type=int, default=15, help="Frames per second")
    parser.add_argument("--width", type=int, default=720, help="Output width")
    parser.add_argument("--out", default="output_assets", help="Output directory")
    
    args = parser.parse_args()
    
    for video in args.videos:
        if os.path.exists(video):
            process_video(video, args.out, args.fps, args.width)
        else:
            print(f"❌ File not found: {video}")
