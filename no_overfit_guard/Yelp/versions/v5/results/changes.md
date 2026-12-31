# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准负面残差混合/失望、交易服务对话；正面回访意图与品质价值；3负2正，词典平衡为主。；PrecisionSurgeon: 收紧正面词守卫、排除否定负面、强调结尾最终态度。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_lex_neg_transaction` | CoverageSynthesizer | 交易/预约/账单负面残差，强词与尾段加权 |
| 新增 | `lf_lex_pos_return_intent` | CoverageSynthesizer | 正面回访/推荐意图，尾部加权，排除负向终判 |
| 新增 | `lf_lex_neg_faint_mixed` | CoverageSynthesizer | 负面混合/淡赞/失望，尾部加权，避开过拟合词 |
| 新增 | `lf_struct_neg_service_dialogue` | CoverageSynthesizer | 服务对话结构：被告知/询问/拒绝+尾段负面终判 |
