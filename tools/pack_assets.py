
import os
import struct
import json

def pack_sequences():
    base_dir = "assets"
    total_videos = 8
    
    print("📦 开始构建高性能资产包...")

    for i in range(1, total_videos + 1):
        seq_name = f"{i:02d}"
        input_dir = f"{base_dir}/frames_{seq_name}"
        output_bin = f"{base_dir}/seq_{seq_name}.bin"
        output_json = f"{base_dir}/seq_{seq_name}.json"
        
        if not os.path.exists(input_dir):
            print(f"⚠️ 跳过: {input_dir} 不存在")
            continue
            
        # Get sorted file list
        files = sorted([f for f in os.listdir(input_dir) if f.endswith('.webp')])
        
        manifest = []
        offset = 0
        
        with open(output_bin, 'wb') as outfile:
            for fname in files:
                file_path = os.path.join(input_dir, fname)
                size = os.path.getsize(file_path)
                
                with open(file_path, 'rb') as infile:
                    data = infile.read()
                    outfile.write(data)
                
                # Record metadata
                manifest.append({
                    "f": fname,
                    "o": offset, # offset
                    "s": size    # size
                })
                
                offset += size
        
        # Write manifest
        with open(output_json, 'w') as f:
            json.dump(manifest, f)
            
        print(f"✅ 序列 {seq_name} 打包完成: {len(files)} 帧 -> {(offset/1024/1024):.2f} MB")

if __name__ == "__main__":
    pack_sequences()
