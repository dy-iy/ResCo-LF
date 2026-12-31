# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准non-spam残差：操作指导、短祈使建议、汽车参数、质疑感叹、话题观点净分。；PrecisionSurgeon: lf_channel_promotion 两例全误伤；收紧为需叠加推广意图线索，并给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_car_spec_comment` | CoverageSynthesizer | 短文本含汽车术语和数字的参数讨论，判非垃圾。 |
| 新增 | `lf_howto_instruction` | CoverageSynthesizer | 操作指导、设置类句式判为非垃圾，排除引流促销。 |
| 新增 | `lf_topic_opinion_net` | CoverageSynthesizer | 同时含话题词和正面观点词，净分为正时判非垃圾。 |
| 新增 | `lf_skeptical_disbelief` | CoverageSynthesizer | 多标点质疑或惊叹反应判为非垃圾，排除引流。 |
| 新增 | `lf_short_get_suggestion` | CoverageSynthesizer | 短句中的祈使类建议（如just get）判为非垃圾。 |
