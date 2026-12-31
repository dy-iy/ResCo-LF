# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足负面失望/执行差/转折尾判，并扩充正面值得看与意义类净极性规则；PrecisionSurgeon: 收紧正向词边界与否定/演员/来源语境守卫，强负向覆盖并删低收益LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_lex_pos_net_long` | PrecisionSurgeon | delete_delta_q略正且边界误伤多，提供删除候选 |
| 修改 | `lf_pos_tail_turnaround_net` | PrecisionSurgeon | 改词边界计数，排除否定/演员/来源/假设褒扬并加严阈值 |
| 新增 | `lf_neg_concession_tail_turn` | CoverageSynthesizer | 负面：转折词后尾部净负且压过正面推荐 |
| 新增 | `lf_neg_craft_execution_lex` | CoverageSynthesizer | 负面：表演/编剧/节奏等执行层面贬义词 |
| 新增 | `lf_neg_disappoint_fail_long` | CoverageSynthesizer | 负面：失望、失败、未成形等尾部加权净负线索 |
