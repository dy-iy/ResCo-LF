# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类混合失望/结业/抱怨叙事与正类短评、复访背书，lexicon_balance+pattern 互补；PrecisionSurgeon: 保留三LF：正词典加否定/低星/负面结论守卫；服务摩擦排否定等待并查正面肯定；排除短语修否定与词界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加否定前缀、低星评分、开头负面、结论式排除守卫 |
| 新增 | `lf_pos_short_praise` | CoverageSynthesizer | 正类簇0：短评高密度纯褒义，排除转折与否定 |
| 新增 | `lf_neg_complaint_narrative` | CoverageSynthesizer | 负类簇1：投诉叙事词+负面评价词，尾段加权压过早期夸奖 |
