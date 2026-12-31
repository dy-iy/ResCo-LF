# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：价值星级错配、卫生、服务态度、长文本净极性、显式否定；3条lexicon_balance。；PrecisionSurgeon: 优先删除正向delta的staff/recommend，收紧词典净分并加负向守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 加强负向词权重与否定归一化，提高净分阈值 |
| 新增 | `lf_neg_not_quality_explicit` | CoverageSynthesizer | 瞄准显式否定质量：not good/clean、wasn't worth、far from good等。 |
| 新增 | `lf_neg_rude_service_lex` | CoverageSynthesizer | 瞄准服务态度残差：rude、unhelpful、refused等词，需强词或双证据。 |
| 新增 | `lf_neg_sanitary_filth_lex` | CoverageSynthesizer | 瞄准卫生残差：脏污、霉菌、虫害等词，带否定过滤与强词判定。 |
| 新增 | `lf_neg_value_starrating_pattern` | CoverageSynthesizer | 瞄准星级/价格错配：not worth、overpriced、not 4/5 star等显式价值否定。 |
