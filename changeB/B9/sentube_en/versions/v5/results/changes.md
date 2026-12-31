# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补齐non-spam短陈述、口语模糊语、使用体验、视频制作吐槽和泛化讨论残差。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_declarative_fragment` | CoverageSynthesizer | 短陈述/名词短语无链接无价格，非垃圾 |
| 新增 | `lf_video_production_complaint` | CoverageSynthesizer | 吐槽音效/剪辑等制作问题，泛化非垃圾 |
| 新增 | `lf_conversational_hedge_balance` | CoverageSynthesizer | 含双模糊语的口语评论，排除推广词 |
| 新增 | `lf_general_group_remark` | CoverageSynthesizer | 泛化人群/普遍观点陈述，排除引流赚钱 |
