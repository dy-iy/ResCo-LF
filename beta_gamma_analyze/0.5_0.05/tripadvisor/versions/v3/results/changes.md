# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面类残差（脏旧、性价比、服务推诿、否定评价），主用语篇加权净极性与否定模式，辅以正面位置清洁多线索。；PrecisionSurgeon: 收紧三个正向LF：加否定感知计数、强否定压制与推荐后置排除守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改否定感知计数、补负面词与拒斥短语、强否定压制 |
| 新增 | `lf_neg_service_rude_failure` | CoverageSynthesizer | 负面：服务粗鲁/推诿/拒绝多线索，强线索≥2或强线索+弱上下文，瞄准服务失败簇。 |
| 新增 | `lf_neg_negated_praise` | CoverageSynthesizer | 负面：否定正向词与never again，覆盖被正面语境掩盖的否定评价。 |
| 新增 | `lf_neg_value_standard_complaint` | CoverageSynthesizer | 负面：性价比/星级落差投诉（waste money、not 4 star、misleading），瞄准残差簇0/2。 |
| 新增 | `lf_neg_lexicon_late_weight` | CoverageSynthesizer | 负面：长文净极性，后65%负词2倍加权，需≥3负线索且负优于正，突破正面词淹没。 |
