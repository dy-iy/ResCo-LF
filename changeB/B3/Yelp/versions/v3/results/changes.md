# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 本轮补足负面服务/价值/反差长文与正面短评热情，采用加权词典与结构模式。；PrecisionSurgeon: 三项LF均保留并收紧边界：加否定/语境守卫和负面词，降低误伤，不删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_endorsement_weighted` | CoverageSynthesizer | 正面：长文总结段正向推荐/情感加权。 |
| 新增 | `lf_neg_service_friction` | CoverageSynthesizer | 负面：服务摩擦模式，等待/告知/未解决等线索。 |
| 新增 | `lf_neg_contrast_weighted` | CoverageSynthesizer | 负面：长文先扬后抑，后段/转折后负向词加权。 |
