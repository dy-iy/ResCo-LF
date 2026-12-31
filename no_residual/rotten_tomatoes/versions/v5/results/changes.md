# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准双类召回缺口：负面用避看、次品比较、执行失败；正面用重磅褒词与情感共鸣。；PrecisionSurgeon: 修两处词表LF边界：否定/让步/反事实/转折后失效守卫；falls_short去删双候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 补让步however+ly、转折后失效语和反事实条件降权 |
| 新增 | `lf_new_pos_emotional_resonance` | CoverageSynthesizer | 正面：情感共鸣、美学、艺术性词，尾部加权。 |
| 新增 | `lf_new_neg_execution_failure` | CoverageSynthesizer | 负面：执行失败与贬义工艺词，无正词时判负。 |
| 新增 | `lf_new_pos_rave_superlative` | CoverageSynthesizer | 正面：震撼级褒词与经典、必看，排除否定。 |
| 新增 | `lf_new_neg_lesser_retread` | CoverageSynthesizer | 负面：续集翻拍不如原作、炒冷饭、既视感。 |
