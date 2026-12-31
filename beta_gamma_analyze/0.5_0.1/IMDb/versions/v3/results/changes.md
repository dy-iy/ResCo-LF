# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面长评残差与正面结论子簇，3条负面+2条正面，主用净极性词库与结论/警示模式。；PrecisionSurgeon: 对正向推荐加否定/假设/转折与结尾强负守卫，并设删除候选；净尾与结论LF改双向加权和负结尾拦截。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | 删除收益为正且误伤多，直接删除 |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 词频改双向尾权重，补否定窗口与强负结尾 |
| 新增 | `lf_neg_lexicon_long` | CoverageSynthesizer | 负面长评净极性词库，尾段加权，覆盖有亮点但整体差评 |
| 新增 | `lf_pos_lexicon_long` | CoverageSynthesizer | 正面长评净极性词库，尾段加权，覆盖优秀表演等 |
| 新增 | `lf_pos_endorse_emotion` | CoverageSynthesizer | 正面情感结语句式，覆盖喜爱/惊喜/必看 |
