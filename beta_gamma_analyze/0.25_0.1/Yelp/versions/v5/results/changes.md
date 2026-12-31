# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类召回落后，瞄准混合服务、问责叙事与低星残差；正类补充友好短评与混合背书。；PrecisionSurgeon: 收紧正负词典的否定/转折与终句判定，修复头发与脏污误触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 扩展负面词与改去他处模式，并收紧含负面词时的正票条件 |
| 修改 | `lf_pos_endweighted_lex` | PrecisionSurgeon | 补充否定词与终句强负守卫，避免混合评论结尾强负仍判正 |
| 新增 | `lf_neg_low_star_explicit` | CoverageSynthesizer | 显式0-2星评价直接判负，高精度覆盖低星残差 |
| 新增 | `lf_pos_friendly_overall_balance` | MicroRepair | 加入否定窗口扣减正词，并对强烈负面短语及尾段负面转折提高正判门槛 |
| 新增 | `lf_neg_accountability_narrative` | CoverageSynthesizer | 投诉叙事中致电/被敷衍且未解决，瞄准问责簇 |
