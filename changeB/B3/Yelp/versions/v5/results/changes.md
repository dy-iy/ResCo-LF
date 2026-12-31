# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 优先补负类召回：平庸食物、转折后差评、永不回头模式；辅以让步后正面与强调式好评。；PrecisionSurgeon: 三LF均保留；分别加否定/转折守卫、排除'不能更推荐'与局部贬斥语境、星级与强负证据守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_never_again_pattern` | CoverageSynthesizer | 负类明确反推荐：不再光顾、不值、浪费钱 |
| 新增 | `lf_pos_delight_emphasis` | CoverageSynthesizer | 正类强调与感叹式好评，负线索须极少 |
| 新增 | `lf_neg_meh_mediocre` | CoverageSynthesizer | 瞄准负类cluster2平庸餐食：净极性与尾段加权判负 |
