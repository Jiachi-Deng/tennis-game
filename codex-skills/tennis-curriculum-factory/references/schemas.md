# 数据格式（最小够用版）

这些字段不是为了“好看”，而是为了：后面能合并、能统计、能引用、能迭代更新。

## `01_sources.csv` columns

必填：
- `source_id`: 唯一 ID，例如 `yt_essentialtennis_serve_001`
- `technique`: 例如 `发球` / `Serve`
- `title`
- `url`
- `channel_or_author`
- `source_type`: `youtube|article|course|paper|other`
- `date`（可选）
- `level_target`: `beginner|intermediate|advanced|pro|mixed|unknown`
- `quality_score`: `1-5`
- `rights`: `cc|licensed|own|unknown|not_ok`

建议填（越全越好）：
- `key_timestamps`: 用分号分隔，例如 `02:15; 05:44; 08:10`
- `subskills`: 用分号分隔（你自己的子技术点标签）
- `notes`

## `03_claims.jsonl`（每行一个 JSON）

最小字段（每行一个 JSON）：
- `claim_id`: 唯一 ID，例如 `serve_toss_height_001`
- `technique`
- `subskill`
- `phase`（可选）
- `claim_text`: “一句话主张”，要能练、能检查
- `context`: 适用条件（水平、意图、限制，比如伤病/身高/站位）
- `mechanism`: “为什么”（可选但强烈建议）
- `cues`: 提示词数组（可选）
- `common_errors`: 常见错误数组（可选）
- `evidence`: 证据数组，每条包含：
  - `source_id`
  - `time`: 视频用 `MM:SS` 或 `HH:MM:SS`；文章用 `anchor`
  - `quote_or_summary`: 支持这条主张的一小段原话/摘要（严禁编）
- `stance`: `support|oppose|neutral|depends`
- `confidence`: `high|medium|low`

## 在 Markdown 里怎么写引用

正文引用格式：`[@source_id 02:15]` 或 `[@source_id anchor:section-name]`。
