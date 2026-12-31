# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 针对non-spam残差：短反应、持有体验、迟疑对话、开放问句、转折评价互补覆盖；PrecisionSurgeon: lf_channel_promotion 精确率为0且删除有正收益，收紧为仅显式引导订阅/查看频道，另给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_casual_short_reaction` | CoverageSynthesizer | 短文本含随意情绪词/表情且无推广信号→0 |
| 新增 | `lf_contrastive_opinion_non_spam` | CoverageSynthesizer | 转折后含正负评价词，无推广/链接→0 |
| 新增 | `lf_conversational_hedge_stance` | CoverageSynthesizer | 含思考/迟疑对话标记并带评价词→0 |
| 新增 | `lf_ownership_experience_non_spam` | CoverageSynthesizer | 第一人称持有/体验+产品词，排除推广→0 |
| 新增 | `lf_open_discussion_question` | CoverageSynthesizer | 开放式讨论问句（非参数询问），无引流→0 |
