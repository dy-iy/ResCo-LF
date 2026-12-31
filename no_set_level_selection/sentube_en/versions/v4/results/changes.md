# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 残差覆盖：3条休闲评论非垃圾（设备/对话/视频内容），2条引流推广垃圾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_tech_auto_opinion_non_spam` | CoverageSynthesizer | 设备或汽车词与观点或疑问词组合、无推广词，判非垃圾 |
| 新增 | `lf_offer_join_money_spam` | CoverageSynthesizer | 免费竞拍或快速赚钱加行动号召，判为垃圾推广 |
| 新增 | `lf_video_comment_non_spam` | CoverageSynthesizer | 谈论视频、评论或频道内容且无链接，判非垃圾 |
