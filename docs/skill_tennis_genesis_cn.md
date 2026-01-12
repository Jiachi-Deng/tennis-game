<skill_definition>
  <name>tennis-genesis-cn</name>
  <description>教程基石构建器。接收一个高质量长视频，利用 Gemini/Manus 生成结构完美的 v1.0 交互式教材，并自动拆分为独立模块。</description>
  <inputs>
    <input name="seed_video_path">种子视频路径（30分钟+）</input>
    <input name="technique_name">技术名称</input>
  </inputs>
  <workflow>
    <step name="上下文注入">
      1. 读取 `project_context.md`（项目背景、愿景、视觉铁律）。
      2. 读取 `schema_definition.md`（严格的输出格式标准）。
    </step>
    <step name="全量分析">
      1. 调用 `tool_gemini_vision` 对种子视频进行全量分析。
      2. **SYSTEM PROMPT**: 
         "你是【网球大一统教程】的首席架构师。
         请仔细阅读 `project_context.md` 中的愿景和铁律。
         你的任务是观看视频，并严格按照 `schema_definition.md` 的格式，生成该技术动作的 v1.0 终极教程。
         
         **关键要求**：
         - **图文对应**：视频中的每一个关键动作，必须标注 `[📸 SNAPSHOT @ MM:SS]`，特别是当教练做示范而很少说话时。
         - **严谨性**：每一句原理分析，必须带时间戳引用。
         - **结构**：严格遵守 H2(模块) -> H3(指令) -> Details(原理/争议) 的层级。"
    </step>
    <step name="结构化输出">
      1. 将分析结果转换为标准 Markdown。
      2. 格式要求：
         - `## 标题` (对应模块)
         - `### 可见层` (Action + Snapshot Placeholder)
         - `### 展开层` (Why + Mechanics + Error)
         - `### 深度层` (Controversy + Pro Variations)
         - `### 练习层` (Drills)
    </step>
    <step name="模块化拆分">
      1. 按 `## 标题` 切分文件。
      2. 存储到 `data/{technique_name}/modules/`。
      3. 生成 `index.json` 记录模块顺序和 ID。
    </step>
  </workflow>
</skill_definition>