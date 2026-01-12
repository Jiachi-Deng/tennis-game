<skill_definition>
  <name>tennis-scout-cn</name>
  <description>网球资源搜索与筛选代理。负责根据技术点生成多维度关键词，通过 Web Search 获取大量 URL，并根据白名单和质量规则筛选出 Top N 视频列表。</description>
  <inputs>
    <input name="technique_name">目标技术名称（例如："正手", "截击", "反手"）</input>
    <input name="target_count">目标保留数量（建议 50）</input>
  </inputs>
  <workflow>
    <step name="关键词裂变">
      1. 生成关键词矩阵（Query Matrix），确保覆盖不同侧面：
         - 基础教学：`{technique_name} tennis tutorial`
         - 进阶原理：`{technique_name} biomechanics`, `{technique_name} physics`
         - 纠错指南：`common mistakes {technique_name} tennis`
         - 慢动作分析：`{technique_name} slow motion analysis`
         - 职业球员：`Federer {technique_name}`, `Djokovic {technique_name}`
    </step>
    <step name="广域侦察">
      1. 使用 `search_web` 工具并行搜索所有关键词（限定 `site:youtube.com`）。
      2. 收集所有返回的视频 URL 和标题。
    </step>
    <step name="智能过滤">
      1. **频道白名单匹配**：优先保留 ["Top Tennis Training", "Daily Tennis Lesson", "Feel Tennis", "RacquetFlex", "Essential Tennis", "Total Tennis Domination", "Intuitive Tennis", "The Tennis Vault", "2MinuteTennis"] 等知名频道的视频。
      2. **去重**：通过 Video ID 剔除重复项。
      3. **排除负面样本**：剔除包含 "High School Match", "Vlog", "Funny", "Compilation", "Live Stream" 等关键词的视频。
      4. **排序**：优先 `Tier 1` (白名单频道)，其次是搜索排名靠前的结果。
    </step>
    <step name="清单输出">
      1. 输出一个 `scout_result_{technique_name}.json` 文件，包含筛选后的 URL 列表、标题和来源频道，供人工审核或下一步骤使用。
    </step>
  </workflow>
  <constraints>
    - 确保搜索词必须包含 `tennis`，防止搜到乒乓球或羽毛球教程。
    - 输出的 URL 必须是有效的 YouTube 视频链接，而非频道主页。
  </constraints>
</skill_definition>