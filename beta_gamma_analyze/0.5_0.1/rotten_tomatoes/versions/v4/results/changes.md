# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负面/正面残差簇：净极性加权平衡、否定失联、平庸工艺与推荐句式，覆盖落后类别；PrecisionSurgeon: 收紧否定与转折守卫，修复never fails误报，保守处理观众褒义词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 增加过度/条件/否定/强负面守卫，过滤褒义误报 |
| 修改 | `lf_negative_falls_short` | PrecisionSurgeon | 排除never/not fail to，避免否定误报 |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 本地否定窗口并扩充负面词，过滤误报 |
| 新增 | `lf_pos_endorsement_pattern` | MicroRepair | 限定bravo须独立感叹，并对正向短语后出现的转折或贬义词设守卫 |
