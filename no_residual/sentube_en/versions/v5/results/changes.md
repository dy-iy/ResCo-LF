# v3 → v5

本轮决策：新增 LF。CoverageSynthesizer: 为non-spam新增争辩质疑、粗口吐槽、时间戳反应、模糊限定四类候选，并用搜索引擎软推广补足spam召回。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_profanity_rant_nonpromo` | CoverageSynthesizer | 无推广、无链接的粗口吐槽或情绪宣泄短评，属正常评论 |
| 新增 | `lf_timestamp_video_reaction` | CoverageSynthesizer | 用时间戳指认视频片段并伴随即时反应，属于观看评论 |
| 新增 | `lf_discourse_hedge_qualify` | CoverageSynthesizer | 多条限定、让步或模糊语篇标记的长评论，正常讨论而非广告 |
