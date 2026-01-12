# 版权/合规闸门（务实检查清单）

这个技能可以帮你“规划”素材与制作清单，但不能替你获得任何版权授权。

## 保守原则（宁可少用，也别踩雷）

- 如果 `rights=unknown`（不确定）或 `rights=not_ok`（明确不行），就不要基于该视频做“二次生成/视频生视频”等衍生素材。
- 优先使用以下几类来源：
  - `cc`：明确允许复用的授权
  - `own`：你自己拍摄的素材
  - `licensed`：你已获得许可的素材
  - 抽象示意：骨架/线稿/简模，不复刻可识别的人物特征

补充说明：
- 如果版权不清楚，就默认不能用来生成可发布的视频素材；你可以先做“文字+示意图”，等后面拿到授权再补视频。

## `06_media_manifest.json` 里每个素材至少要存什么

- `source_id`
- `timestamp_range`
- `rights`（必须是 `cc|licensed|own`）
- `transformation`: `diagram|skeleton|stylized_v2v|gif_from_cc|other`
- `notes`: 为什么这样做是合规的（简短说明）
