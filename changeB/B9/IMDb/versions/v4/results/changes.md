# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: Negative召回落后：用否定感知、质量缺陷、潜力落差词典三路补负类；正类用泛化赞美与表演幽默词典。；PrecisionSurgeon: 删除强正短语LF；收紧两平衡LF的语境、否定与尾段判据

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_strong_review` | PrecisionSurgeon | 删除收益为正且短语易被剧情/对比误触发 |
| 新增 | `lf_neg_negation_aware_lexicon` | CoverageSynthesizer | 负类：否定正向词转负并计分，净负投0 |
| 新增 | `lf_pos_performance_humor_lexicon` | CoverageSynthesizer | 正类：表演/幽默/享受类词典净正投1 |
| 新增 | `lf_neg_quality_lexicon_balance` | CoverageSynthesizer | 负类：质量缺陷词净分+后段加权，低正分投0 |
