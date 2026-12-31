# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负类召回落后，3条负类(质量词典/期待落差/第一人称)与2条正类(逆评辩护/工艺赞美)，侧重词典平衡与尾部加权。；PrecisionSurgeon: 收紧正向推荐与结论短语的否定/条件/转折守卫，并重构净尾得分须结论段正向

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | 删除收益为正且难简单修复，直接删除候选 |
| 修改 | `lf_pos_verdict_phrase` | PrecisionSurgeon | 为短语加前置否定和局部负面语境守卫，减少反讽误报 |
| 新增 | `lf_neg_quality_lex_tail` | CoverageSynthesizer | 负类：枯燥低质、差评词尾部加权，补召回。 |
| 新增 | `lf_pos_craft_praise_lex` | CoverageSynthesizer | 正类：表演导演工艺赞美，词典净分尾部加权。 |
| 新增 | `lf_neg_expectation_gap` | CoverageSynthesizer | 负类：期待落空与失望短语，模式互补。 |
| 新增 | `lf_pos_underdog_rebuttal` | CoverageSynthesizer | 正类：为差评辩护、被低估/隐藏佳作。 |
| 新增 | `lf_neg_firstperson_dislike` | CoverageSynthesizer | 负类：第一人称厌恶与后悔，尾部强信号。 |
