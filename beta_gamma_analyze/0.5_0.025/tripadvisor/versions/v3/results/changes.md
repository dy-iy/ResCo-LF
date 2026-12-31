# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负类残差：尾部加权净极性、星级落差与性价比、否定信号、房间卫浴、员工态度五类互补LF。；PrecisionSurgeon: 修复员工与推荐 LF 的正面误伤，并重构正负词典的词边界与否定语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 增加整体负面词校验，避免正文出现正面员工词时仍误报正面 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 按词边界计数，把否定前缀计为负面并扩充负面词，减少子串误匹配 |
| 新增 | `lf_neg_room_condition_lex` | CoverageSynthesizer | 负类；房间脏污、异味、虫害、破旧与施工噪音。 |
| 新增 | `lf_neg_tail_lex` | CoverageSynthesizer | 负类长文；尾部加权净极性抵消零散正面词。 |
| 新增 | `lf_neg_negation_signals` | CoverageSynthesizer | 负类；否定+正面或缺失服务的关键否定信号。 |
