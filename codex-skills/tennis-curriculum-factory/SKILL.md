---
name: tennis-curriculum-factory
description: 把大量英文网球教学（Google/YouTube等）整合成“可追溯引用的总教程”：每个技术收集50+优质来源→带时间戳抽取技术主张（Claim）→术语归一→总结共识与争议→写长文主文档→做“下拉折叠”的短文版本→生成多媒体制作清单（含版权/合规闸门）。
metadata:
  short-description: 端到端网球教程整合工作流
---

# 网球教程集成工厂（tennis-curriculum-factory）

把很多英文网球教程（Google/YouTube等）变成一套“能学会、能追溯来源、默认短但可展开变长”的教程体系，并给出图片/动图/视频的制作清单。

## 超小白快速开始（每个技术都照着做一遍）

1. 先创建这个技术的文件夹（建议从“发球”开始）：
   - 运行：`python3 codex-skills/tennis-curriculum-factory/scripts/init_technique.py --technique "发球" --root tennis_kb`
2. 收集 50+ 个来源（先求数量，再做筛选）：
   - 打开并填写：`tennis_kb/<technique_slug>/01_sources.csv`
3. 把证据“落地成文字”（否则后面没法严谨引用）：
   - 每个来源一份字幕/笔记，放到：`tennis_kb/<technique_slug>/02_transcripts/`
   - 如果你有 `.srt` 字幕，转换成带时间戳的纯文本：
     - `python3 codex-skills/tennis-curriculum-factory/scripts/srt_to_txt.py --in file.srt --out file.txt`
4. 从字幕/笔记里抽取“技术主张”（Claim），并带上来源+时间戳：
   - 写进：`tennis_kb/<technique_slug>/03_claims.jsonl`
   - 格式看这里：`codex-skills/tennis-curriculum-factory/references/schemas.md`
5. 写长文主文档（像论文一样严谨，但按模块写，方便以后复用）：
   - `tennis_kb/<technique_slug>/04_analysis_long.md`
6. 做短文折叠版（默认短，想看“为什么”就点开）：
   - `tennis_kb/<technique_slug>/05_tutorial_frontend.md`
7. 图片/视频制作清单（先列需求，再做素材和合规）：
   - 在 `05_tutorial_frontend.md` 里写占位符，例如：`[插入视频：奖杯位-髋肩分离]`、`[插入图片：击球点-拍面角度]`
   - 生成清单：`python3 codex-skills/tennis-curriculum-factory/scripts/extract_media_placeholders.py --in tennis_kb/<technique_slug>/05_tutorial_frontend.md --out tennis_kb/<technique_slug>/06_media_manifest.json`

## 三条硬规则（最重要）

- 严禁捏造引用：每个结论都必须能追溯到来源，并有时间戳（文章用段落锚点）。
- “争议点”要写成“条件分支”：在什么情况选 A，在什么情况选 B，而不是只站队一个答案。
- 先过版权/合规闸门再做多媒体：见 `codex-skills/tennis-curriculum-factory/references/rights.md`。

## 9 个工作流（你之前那套，完整保留）

这 9 个工作流分别写成了 9 个独立 Markdown（你只用看对应那一份就行）：
- 01 建库与拆解：`codex-skills/tennis-curriculum-factory/references/workflows/01_setup_and_ontology.md`
- 02 收集与筛选（50+）：`codex-skills/tennis-curriculum-factory/references/workflows/02_harvest_and_triage.md`
- 03 获取字幕与笔记：`codex-skills/tennis-curriculum-factory/references/workflows/03_evidence_capture.md`
- 04 抽取 Claim：`codex-skills/tennis-curriculum-factory/references/workflows/04_claim_extraction.md`
- 05 术语归一与合并：`codex-skills/tennis-curriculum-factory/references/workflows/05_normalize_and_merge.md`
- 06 共识 vs 争议：`codex-skills/tennis-curriculum-factory/references/workflows/06_consensus_vs_controversies.md`
- 07 写长文主文档：`codex-skills/tennis-curriculum-factory/references/workflows/07_write_longform.md`
- 08 做折叠短文：`codex-skills/tennis-curriculum-factory/references/workflows/08_repackage_progressive_disclosure.md`
- 09 多媒体清单与合规：`codex-skills/tennis-curriculum-factory/references/workflows/09_media_manifest_and_rights.md`

## 提示词模板（按需使用）

模板在这里（按需复制其中一小段就行，不要整份全贴）：
- `codex-skills/tennis-curriculum-factory/references/prompts.md`

