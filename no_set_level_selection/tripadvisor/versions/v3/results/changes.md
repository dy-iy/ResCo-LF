# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准negative残差簇（混合长评负面尾段、卫生陈旧、性价比、服务态度），4条lexicon_balance + 1条pattern；PrecisionSurgeon: 收紧正向LF的整体负面守卫与负向LF的正面语境守卫，清理孤立缺陷误判，并为高delete_delta_q项备删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 加整体负面裁决守卫，避免负向长文中的局部好评误报 |
| 新增 | `lf_neg_lex_contrast_net` | CoverageSynthesizer | 长评净极性：负面词加权，转折词后与尾段60%后权重×2，覆盖混合负面长评 |
| 新增 | `lf_neg_service_attitude_pattern` | CoverageSynthesizer | 服务态度模式：rude/unhelpful直接命中，或员工/服务+负面形容多线索命中 |
| 新增 | `lf_neg_value_disappoint_lex` | CoverageSynthesizer | 性价比与失望判定簇：not worth/overpriced/not as described/let down |
| 新增 | `lf_neg_hygiene_wear_lex` | CoverageSynthesizer | 卫生与陈旧设施语义簇：dirty/filthy/worn/broken/异味≥2线索且净负 |
