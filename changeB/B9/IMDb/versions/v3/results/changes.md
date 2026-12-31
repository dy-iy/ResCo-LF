# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类长评失望/续集对比及正类强情感、喜爱赞美；混合词典平衡与模式。；PrecisionSurgeon: 收紧三个正类LF的否定/条件推荐/负面语境守卫；低增益推荐LF另附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | delete_delta_q>0，覆盖率低且难以干净修复 |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 扩展否定词距至4词，屏蔽“how not”类非评价搭配，要求尾段净分正 |
| 修改 | `lf_pos_verdict_phrase` | PrecisionSurgeon | 为判定短语加前置否定与强负面邻域守卫，防“not worth seeing”误触发 |
| 新增 | `lf_neg_disappointed_balance` | CoverageSynthesizer | 负类长评：失望/枯燥词净负分，转折与尾部加权。 |
| 新增 | `lf_pos_impact_balance` | CoverageSynthesizer | 正类：强情感/质量词净正分，尾部加权并压制负面词。 |
| 新增 | `lf_neg_contrast_tail` | CoverageSynthesizer | 负类：定位末次转折后的消极总结，覆盖先扬后抑。 |
