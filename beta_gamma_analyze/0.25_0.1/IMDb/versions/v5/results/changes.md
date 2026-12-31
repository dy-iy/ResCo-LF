# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类中庸、剧本缺陷、预期落差与正类情感回报、表演赞美，采用3条净极性+2条语篇平衡新范式。；PrecisionSurgeon: 收紧三个LF的否定/转折守卫与尾部负面结论否决，防止误收正面词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 加否定窗口、空头承诺排除与尾部负面结论否决 |
| 修改 | `lf_pos_tail_lexicon_balance` | PrecisionSurgeon | 否定感知计分、重复封顶、尾部负面结论否决 |
| 新增 | `lf_pos_emotional_payoff_balance` | CoverageSynthesizer | 正类情感回报/满足结局，尾部净正判正 |
| 新增 | `lf_neg_script_logic_defects` | CoverageSynthesizer | 负类剧本/对白/逻辑硬伤，尾部净负 |
| 新增 | `lf_neg_expectation_disappointment` | CoverageSynthesizer | 负类预期落空/可惜转折，尾部加权判负 |
