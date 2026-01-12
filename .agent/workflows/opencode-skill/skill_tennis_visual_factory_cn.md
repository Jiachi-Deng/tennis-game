<skill_definition>
  <name>tennis-visual-factory-cn</name>
  <description>AI 视频生成素材预处理流水线。负责动作片段裁剪、去噪，并为 Kling/Hailuo 等工具编写精确的提示词。</description>
  <inputs>
    <input name="video_files">原始视频文件</input>
    <input name="key_timestamps">需要可视化的关键时间段（例如："02:15-02:18"）</input>
  </inputs>
  <workflow>
    <step name="片段裁剪">
      1. 使用 `ffmpeg` 精确裁剪视频片段（建议 2-4 秒，这是 AI 视频生成的最佳时长）。
      2. 移除音轨。
      3. 调整分辨率至 720p（平衡清晰度与 AI 生成速度）。
      4. 导出文件名：`reference_clip_{id}.mp4`。
    </step>
    <step name="提示词工程">
      1. 分析画面内容（摄像机角度、动作速度）。
      2. 生成 **生成清单 (Generation Manifest)**（注：提示词保留英文以确保 AI 理解准确）：
         - **Positive Prompt**: "Full body shot, minimal 3d character, glowing joints, white grid background, highly detailed motion, 4k, smooth animation, tennis serve motion"
         - **Negative Prompt**: "distorted hands, extra limbs, blur, background crowd, racket glitch, messy clothes, realistic face"
         - **Motion Strength**: 0.65 (保留动作特征)
         - **Style Strength**: 0.8 (覆盖原有外观)
    </step>
    <step name="批量清单输出">
      1. 输出 CSV 或 JSON 文件，建立 `文件名` <-> `提示词` 的对应关系。
    </step>
  </workflow>
  <constraints>
    - 筛选素材时，剔除严重运动模糊或相机抖动的片段。
    - 提示词必须针对“视频生视频 (Video-to-Video)”优化，而非“文生视频”。
  </constraints>
</skill_definition>