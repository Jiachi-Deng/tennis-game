import os
import time
import json
import google.generativeai as genai
from dotenv import load_dotenv

# 使用前请确保设置了 GOOGLE_API_KEY 环境变量
# pip install google-generativeai python-dotenv

load_dotenv()

def analyze_video_with_gemini(video_path, output_path):
    """
    使用 Gemini 1.5 Pro 对网球视频进行多模态分析，提取 Claim 结构。
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment.")
        return

    genai.configure(api_key=api_key)

    print(f"Uploading file: {video_path}...")
    video_file = genai.upload_file(path=video_path)
    print(f"Completed upload: {video_file.uri}")

    # 等待视频处理完成
    while video_file.state.name == "PROCESSING":
        print('.', end='')
        time.sleep(2)
        video_file = genai.get_file(video_file.name)

    if video_file.state.name == "FAILED":
        print("Video processing failed.")
        return

    print(f"\nVideo is ready. State: {video_file.state.name}")

    # 定义 Prompt 和 Schema
    prompt = """
    作为一个专业的网球生物力学分析师，请观看这段视频，并提取所有的技术主张 (Claims)。
    
    对于每一个技术点，请严格按照以下 JSON 格式输出：
    {
      "claims": [
        {
          "claim_text": "一句话主张（例如：引拍时拍头应指向天空）",
          "context": ["适用水平", "握拍方式", "战术场景"],
          "mechanism": "为什么这样做有效？（力学原理/动力链/稳定性）",
          "cues": ["执行时的感觉", "视觉注意点"],
          "errors": ["常见的错误做法"],
          "evidence": {
            "timestamp": "MM:SS (发生的确切时间)",
            "visual_detail": "视频中画面的具体描述（例如：肘部弯曲约90度）"
          },
          "confidence": "Main (核心) | Side (次要) | Passing (随口一提)"
        }
      ]
    }
    
    请确保提取尽可能详细，尤其是那些只在画面中展示而在语音中没有详细说明的细节（Visual Gain）。
    """

    model = genai.GenerativeModel(model_name="gemini-1.5-pro-latest")
    
    print("Analyzing...")
    response = model.generate_content([video_file, prompt],
                                      generation_config={"response_mime_type": "application/json"})
    
    # 保存结果
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(response.text)
    
    print(f"Analysis saved to {output_path}")

    # 清理云端文件（可选）
    # genai.delete_file(video_file.name)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python tool_gemini_vision.py <video_path>")
    else:
        video_input = sys.argv[1]
        json_output = video_input.replace(".mp4", "_gemini.json")
        analyze_video_with_gemini(video_input, json_output)
