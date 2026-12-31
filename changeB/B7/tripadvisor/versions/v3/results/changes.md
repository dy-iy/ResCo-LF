# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差：性价比失望、房间卫生噪音、入住服务、星级落差、结尾否定判决；尾部加权词典为主，星级模式为辅。；PrecisionSurgeon: 收紧正面LF否定与语境守卫，修复词边界误计，保留高覆盖词典LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_helpful_staff` | PrecisionSurgeon | delete_delta_q>0且误伤多，候选删除 |
| 修改 | `lf_positive_recommend_or_return` | PrecisionSurgeon | 扩展后置否定窗口，近邻负面词时弃权 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 词边界匹配防子串误计，加前置否定守卫与负面词 |
| 新增 | `lf_neg_value_disappointment` | CoverageSynthesizer | 覆盖性价比/失望负面簇，词典净分+尾部加权 |
| 新增 | `lf_neg_service_checkin_lex` | CoverageSynthesizer | 覆盖入住与服务失败负面簇，服务词典净分对比 |
| 新增 | `lf_neg_star_quality_pattern` | CoverageSynthesizer | 覆盖星级落差负面簇，正则匹配非4/5星类表述 |
| 新增 | `lf_neg_room_hygiene_lex` | CoverageSynthesizer | 覆盖房间卫生/噪音/陈旧负面簇，词典净分+尾部加权 |
