# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补0类召回：短问句、第一人称观点、产品闲聊净分；加1类推荐漏斗结构；PrecisionSurgeon: lf_channel_promotion 精度为 0，删收益为正，直接删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_third_party_recommendation_funnel` | CoverageSynthesizer | 搜索引导加第三方见证式推荐漏斗，判1类 |
| 新增 | `lf_short_casual_question` | CoverageSynthesizer | 短问句对话无促销词且含第二人称，判0类 |
| 新增 | `lf_hedged_personal_opinion` | CoverageSynthesizer | 第一人称缓和观点加评价词、无促销，判0类 |
