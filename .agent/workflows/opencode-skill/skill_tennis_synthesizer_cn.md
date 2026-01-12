<skill_definition>
  <name>tennis-synthesizer-cn</name>
  <description>深度研究代理。阅读多个视频文稿，识别共识模式和争议点，生成带严谨引用的学术级长文。</description>
  <inputs>
    <input name="transcript_files">清洗后的字幕文稿文件路径列表</input>
    <input name="focus_points">特定技术环节（例如："引拍", "击球点", "随挥"）</input>
  </inputs>
  <workflow>
    <step name="原子化拆解">
      1. 阅读所有文稿。
      2. 针对 `focus_points` 提取具体主张（Claim）。
      3. 构建“观点矩阵”：行 = 来源视频，列 = 技术主张。
    </step>
    <step name="冲突检测">
      1. 识别“高度共识区”：80% 以上来源都同意的点。
      2. 识别“争议区”：存在直接矛盾的观点（如：直臂 vs 弯臂）。
      3. 标记“细微差别”：由握拍方式或站位不同导致的差异。
    </step>
    <step name="长文撰写">
      1. 以严谨、学术的口吻撰写“主文档”。
      2. **强制引用格式**：必须在观点后标注 `[来源: 频道名, 时间戳]`。
      3. 文章结构：
         - **核心铁律 (The Universal Truth)**：不可违背的基础原则。
         - **流派之争 (The Great Divide)**：主要的分歧点及其理由。
         - **情境应用 (The Contextual Nuance)**：何时使用哪种技术。
    </step>
  </workflow>
  <constraints>
    - 严禁捏造引用。每个观点必须能追溯到具体的时间戳。
    - 保持中立。在处理争议时（如不同流派），客观陈述双方优劣，不站队。
  </constraints>
</skill_definition>