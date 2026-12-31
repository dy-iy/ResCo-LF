# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类低质、弃看与期望反转难例及正类辩护残差，采用净极性平衡与结构模式；PrecisionSurgeon: 删除过宽推荐LF，收紧净尾与判词LF的否定/负面结尾守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 增加否定短语与尾部负面净分守卫，减少负评误触 |
| 新增 | `lf_neg_lowquality_balance` | CoverageSynthesizer | 瞄准负类：综合质量贬义词并尾段加权，净负达阈值投0 |
| 新增 | `lf_pos_quality_balance` | CoverageSynthesizer | 瞄准正类：多用强褒义质量词并尾段加权，净正投1 |
| 新增 | `lf_neg_abandon_viewing` | CoverageSynthesizer | 瞄准负类行为弃看结构：未能看完、关掉、睡着、劝退等 |
| 新增 | `lf_neg_expectation_reversal` | CoverageSynthesizer | 瞄准负类期望反转：有潜力/想喜欢但转折后出现贬义词 |
