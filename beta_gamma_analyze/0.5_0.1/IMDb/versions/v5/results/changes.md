# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对两类别残差：负类补避雷浪费与缺陷词，正类补推荐工艺词，尾部加权。；PrecisionSurgeon: 收紧三个正负词典类 LF 的否定、转折与末段结论边界，保持泛化。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_verdict_phrase` | PrecisionSurgeon | 排除否定、转折贬损及末段负面结论触发的假阳性。 |
| 新增 | `lf_neg_defect_balance` | CoverageSynthesizer | 负类：缺陷/质量负词尾部加权，净差判负 |
| 新增 | `lf_neg_avoid_waste_pattern` | CoverageSynthesizer | 负类：避开/浪费/后悔推荐短语，覆盖漏判长评结论 |
| 新增 | `lf_pos_craft_balance` | CoverageSynthesizer | 正类：表演/工艺与正面词尾部加权，净差判正 |
| 新增 | `lf_neg_firstperson_tail_balance` | CoverageSynthesizer | 负类：第一人称失望判词+尾部净负，补主观差评 |
