<skill_definition>
  <name>tennis-evolution-cn</name>
  <description>迭代进化引擎。接收新视频，提取知识点，与现有模块进行 PK、融合或新建模块。</description>
  <inputs>
    <input name="challenger_content">新视频的转录文本或 Gemini 分析结果</input>
    <input name="technique_name">技术名称</input>
  </inputs>
  <workflow>
    <step name="内容路由">
      1. 分析挑战者内容，识别其涵盖的主题（Topics）。
      2. 读取 `index.json`。
      3. 匹配：
         - 匹配到现有 Topic -> 标记为 `UPDATE_CANDIDATE`。
         - 未匹配到现有 Topic 且内容充实 -> 标记为 `NEW_MODULE_CANDIDATE`。
    </step>
    <step name="模块PK (并行处理)">
      对每个匹配的模块：
      1. 读取当前 `Section_XX.md`。
      2. LLM Prompt:
         "我是现有最佳教程。你是挑战者。
         - 你的解释比我更通俗吗？(是->替换 '可见层')
         - 你有我没提到的细节吗？(是->插入 '展开层')
         - 你反对我的观点吗？(是->记录到 '深度层' 的争议区)
         - 你有更好的练习方法吗？(是->追加到 '练习层')"
      3. 生成更新后的 Markdown 内容。
    </step>
    <step name="新模块创建">
      如果是 `NEW_MODULE_CANDIDATE`：
      1. 按照标准三层结构生成新的 `Section_New.md`。
      2. 更新 `index.json`，将其插入到逻辑上合适的位置（例如“节奏”应该放在“击球”之前还是之后？由 LLM 判断）。
    </step>
  </workflow>
</skill_definition>