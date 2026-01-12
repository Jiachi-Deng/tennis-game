<skill_definition>
  <name>tennis-architect-cn</name>
  <description>用户体验（UX）转换器。将密集的网球技术长文转化为“渐进式披露”的交互式数据结构（JSON/Markdown）。</description>
  <inputs>
    <input name="master_document">由蒸馏引擎生成的长文</input>
  </inputs>
  <workflow>
    <step name="内容降维规则">
      对长文中的每个逻辑板块，生成以下三层内容：
      1. **标题 (Headline)**：一句简短有力的行动指令（10个字以内）。
         - 差：关于握拍的说明
         - 好：像握锤子一样握住拍柄
      2. **核心摘要 (TL;DR)**：2-3句话，总结“做什么”和“怎么做”（默认可见）。
      3. **深度解析 (Deep Dive)**：解释“为什么”、生物力学原理及争议细节（默认折叠）。
    </step>
    <step name="JSON结构化">
      1. 将内容映射到严格的 JSON Schema：
      ```json
      {
        "id": "uuid",
        "phase": "准备阶段",
        "ui_component": "accordion",
        "content": {
          "headline": "...",
          "summary_markdown": "...",
          "details_markdown": "...",
          "citations": [{ "source": "...", "time": "..." }]
        }
      }
      ```
    </step>
    <step name="校验">
      1. 检查字数限制（标题 < 20字）。
      2. 验证 JSON 格式合法性。
    </step>
  </workflow>
  <constraints>
    - 输出必须是纯合法的 JSON。
    - 语气：指导性强、干脆利落、令人鼓舞。
    - 摘要部分严禁出现大段文字。
  </constraints>
</skill_definition>