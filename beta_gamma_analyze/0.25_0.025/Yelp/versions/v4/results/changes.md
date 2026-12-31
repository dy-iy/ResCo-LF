# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面等待/服务摩擦、先褒后贬残差及正面性价比、转折回升；采用加权对比与叙事结构；PrecisionSurgeon: 收紧三支正向LF：增加否定转折、负面收尾与意图守卫，避免误判混合评论。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_end_lexicon` | PrecisionSurgeon | 增加负面最终态度与污染/不推荐守卫，并要求尾部正向占优。 |
| 新增 | `lf_neg_narrative_evidence` | CoverageSynthesizer | told/said/asked+负面词叙事证据 |
| 新增 | `lf_neg_praise_then_pivot` | CoverageSynthesizer | 先正面后转折负面，加权尾段净负 |
| 新增 | `lf_pos_value_deal` | CoverageSynthesizer | 性价比正面短语并排除否定/价格抱怨 |
| 新增 | `lf_neg_wait_service_failure` | CoverageSynthesizer | 等待超时+服务负面词，覆盖慢服务投诉 |
