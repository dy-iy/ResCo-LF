# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：预订确认失效、度假村价值失望与强负极性；多数候选瞄准类0，含1条正向补充。；PrecisionSurgeon: 扩展否定守卫并修复价值/正面词汇边界；删除涨分项。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance_net` | PrecisionSurgeon | 增加强负面结论守卫，修正结论截断为最近标记并补充负面短语。 |
| 删除 | `lf_pos_aspect_praise` | PrecisionSurgeon | delete_delta_q>0，删除候选可立即涨分。 |
| 新增 | `lf_neg_expectation_failure_lex` | CoverageSynthesizer | 类0泛化信号：supposed/confirmed/unable/refused等预期失效组合。 |
| 新增 | `lf_neg_lexicon_final35_contrast` | CoverageSynthesizer | 类0长文：末尾35%与转折后加权净负极性，覆盖强负与失望。 |
| 新增 | `lf_neg_booking_confirmation_pattern` | CoverageSynthesizer | 类0预订子簇：双订、超订、确认失效与拒绝履约短语。 |
