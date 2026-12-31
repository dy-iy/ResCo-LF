# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮主攻负类召回，采用3条尾部/体验/服务净极性词典与2条否定期望、价格价值模式。；PrecisionSurgeon: 收紧价值负面误伤与正面总体对比守卫，修复推荐否定上下文。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_overall_lexicon` | PrecisionSurgeon | 高价值覆盖，补负面词与对比惩罚，修正正面误报。 |
| 修改 | `lf_neg_value_service_phrase` | PrecisionSurgeon | 低精度误伤多，加否定与正面总体守卫，非删除。 |
| 新增 | `lf_neg_experience_net_lexicon` | CoverageSynthesizer | 负类漏召回：体验词净极性，负向占优才判负。 |
| 新增 | `lf_neg_tail_verdict_balance` | CoverageSynthesizer | 负类漏召回：尾部净极性加权重，覆盖结尾差评。 |
| 新增 | `lf_neg_service_management_lexicon` | CoverageSynthesizer | 负类服务/管理抱怨：服务负面词典净分胜出。 |
