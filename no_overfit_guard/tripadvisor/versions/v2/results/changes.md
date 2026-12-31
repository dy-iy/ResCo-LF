# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面残差优先：3条覆盖房况/拒绝/结论净极性，2条正向覆盖质量净极性与价值清洁模式；PrecisionSurgeon: 三LF删除均降分故全改：加正向否定例外与强负向共现守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 混合点评中强负向共现时弃权，避免局部好评误伤 |
| 新增 | `lf_pos_quality_lexicon_balance` | CoverageSynthesizer | 正向质量净极性，转折加权覆盖清洁舒适位置 |
| 新增 | `lf_neg_tail_conclusion_lex` | CoverageSynthesizer | 尾段结论负面净极性，抓长评总结不满 |
| 新增 | `lf_neg_strong_rejection_pattern` | CoverageSynthesizer | 精准拒绝短语，补足明确负面结论 |
| 新增 | `lf_pos_value_clean_pattern` | CoverageSynthesizer | 价值与清洁舒适组合模式，正负护栏 |
