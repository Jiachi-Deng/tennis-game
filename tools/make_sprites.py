
import os
from PIL import Image
import math

def create_sprites():
    base_dir = "assets"
    output_dir = "assets/sprites"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Configuration for Mobile (Optimized)
    # 320px is the industry standard for mobile sprite sheets (like TikTok previews)
    # This keeps the total texture size well under 4096px limit
    FRAME_WIDTH = 320 
    
    total_sequences = 8
    
    print("🚀 马斯克模式 v2.0：构建轻量级光速精灵图...")

    for seq_id in range(1, total_sequences + 1):
        seq_name = f"{seq_id:02d}"
        input_dir = f"{base_dir}/frames_{seq_name}"
        
        if not os.path.exists(input_dir):
            print(f"⚠️ Skip {seq_name}")
            continue
            
        files = sorted([f for f in os.listdir(input_dir) if f.endswith('.webp')])
        count = len(files)
        
        if count == 0:
            continue

        # 1. Read first image to get aspect ratio
        first_img = Image.open(os.path.join(input_dir, files[0]))
        aspect = first_img.height / first_img.width
        
        FRAME_HEIGHT = int(FRAME_WIDTH * aspect)
        
        # 2. Calculate Grid (Approx Square for GPU texture optimization)
        # Max texture size on mobile is usually 4096 or 8192.
        # Let's try to keep it under 8192x8192.
        
        cols = math.ceil(math.sqrt(count))
        rows = math.ceil(count / cols)
        
        sprite_width = cols * FRAME_WIDTH
        sprite_height = rows * FRAME_HEIGHT
        
        print(f"Sequence {seq_name}: {count} frames. Grid {cols}x{rows}. Size {sprite_width}x{sprite_height}...")
        
        if sprite_width > 8192 or sprite_height > 8192:
            print("⚠️ WARNING: Texture might be too big for some older phones. Consider reducing frame count or resolution.")

        # 3. Create Canvas
        sprite_sheet = Image.new("RGB", (sprite_width, sprite_height), (0, 0, 0))
        
        # 4. Paste Frames
        for idx, filename in enumerate(files):
            img_path = os.path.join(input_dir, filename)
            with Image.open(img_path) as img:
                # Resize high-quality
                img_resized = img.resize((FRAME_WIDTH, FRAME_HEIGHT), Image.Resampling.LANCZOS)
                
                col = idx % cols
                row = idx // cols
                
                x = col * FRAME_WIDTH
                y = row * FRAME_HEIGHT
                
                sprite_sheet.paste(img_resized, (x, y))
        
        # 5. Save as optimized JPEG
        output_file = f"{output_dir}/sprite_{seq_name}.jpg"
        # Quality 75 is the sweet spot for mobile web
        sprite_sheet.save(output_file, "JPEG", quality=75, optimize=True)
        
        # 6. Save Metadata (columns, rows, total_frames, frame_width, frame_height)
        # We can embed this in JS directly to save a request, or save a tiny JSON.
        # Let's write a manifest json.
        import json
        meta = {
            "cols": cols,
            "rows": rows,
            "count": count,
            "fw": FRAME_WIDTH,
            "fh": FRAME_HEIGHT,
            "sw": sprite_width,
            "sh": sprite_height
        }
        with open(f"{output_dir}/sprite_{seq_name}.json", "w") as f:
            json.dump(meta, f)
            
        print(f"✅ Sprite {seq_name} Created: {(os.path.getsize(output_file)/1024/1024):.2f} MB")

if __name__ == "__main__":
    create_sprites()
