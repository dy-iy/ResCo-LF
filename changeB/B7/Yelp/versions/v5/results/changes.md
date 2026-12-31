# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮补足负面服务态度、体验恶化与混合差评尾部，并新增正面转折褒奖与辩护式好评。；PrecisionSurgeon: 收紧三个 LF 的否定、转折和结尾判定边界，避免褒贬混合时误判

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_food_quality_balance` | PrecisionSurgeon | 增加否定、失望或喊停的结尾判定，识别 wasnt bad 与 used to，消除混合评价误判为正面 |
| 新增 | `lf_pos_contrast_praise_tail_balance` | CoverageSynthesizer | 覆盖先抑后扬正面长评，尾部褒奖词加权并压制零星负面词。 |
| 新增 | `lf_neg_dissatisfied_verdict_balance` | CoverageSynthesizer | 瞄准先扬后抑长评，尾部加权捕捉不推荐、不回头与失望结论。 |
| 新增 | `lf_neg_owner_attitude_tail_lex` | CoverageSynthesizer | 瞄准负面服务/店主态度残差，尾部加权并处理正面服务词干扰。 |
| 新增 | `lf_neg_deterioration_pattern` | CoverageSynthesizer | 覆盖“以前喜欢、现在变差”的负面残差，识别持续恶化与不再值得。 |
| 新增 | `lf_pos_defend_praise_pattern` | MicroRepair | 为推荐/价值类褒奖句式增加否定、贬义去向及负面语境守卫 |
