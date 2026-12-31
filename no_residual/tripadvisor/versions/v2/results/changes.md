# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮3条负面（词典净极性、失望结论、价格服务模式）+2条正面（热情结论模式、描述词典），覆盖长文。；PrecisionSurgeon: 三条LF均非删除型误伤：补习语/指向/整体负面守卫收紧边界，均保留不删

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 强负面整体判定时弃权，跳过wait/hesitate等肯定习语 |
| 新增 | `lf_pos_overall_lexicon` | CoverageSynthesizer | 正面：舒适清洁服务价值的净极性词典，多线索门槛 |
| 新增 | `lf_neg_overall_lexicon` | CoverageSynthesizer | 负面：长文净极性词典+转折/尾段加权，抓整体不满 |
| 新增 | `lf_neg_value_service_phrase` | CoverageSynthesizer | 负面：价格、服务态度与收费陷阱的强短语模式 |
| 新增 | `lf_neg_dissatisfied_verdict` | CoverageSynthesizer | 负面：失望与预期违背短语+后段结论加权 |
