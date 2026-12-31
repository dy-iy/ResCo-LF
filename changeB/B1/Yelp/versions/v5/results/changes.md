# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮聚焦负类召回，混合评价结尾与长文尾部负面，辅以短评正向和推荐模式。；PrecisionSurgeon: 三个正类LF收紧边界：去历史褒义、竞品推荐与最终负面，补否定及负面词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_service_friction` | CoverageSynthesizer | 服务摩擦词与负面评价共现，补负类服务差评 |
