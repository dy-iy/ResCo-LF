# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差簇：失望判词/性价比星级/员工态度/欺骗外观/客房舒适，3条净极性+2条结构模式。；PrecisionSurgeon: 收紧员工/推荐/LF词典的否定与负面守卫，删除低收益LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 加负面词守卫，避免负面点评因员工词误判 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改词边界计数并加否定与强负面权重，防子串误计 |
| 新增 | `lf_neg_room_comfort_lb` | CoverageSynthesizer | 净极性结合客房不适/脏乱/噪音/无景观等强负词，抵消正面客房词。 |
| 新增 | `lf_neg_staff_attitude_lb` | CoverageSynthesizer | 净极性聚焦员工态度贬义，服务正面词抵消，覆盖服务失败残差。 |
| 新增 | `lf_neg_value_star_rating` | CoverageSynthesizer | 精准匹配不值、超价、不达星级、非五星标准等性价比否定表述。 |
