# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负面召回：负面净极性、短评否定、不足中庸结构；正面向赞语与作品评价。；PrecisionSurgeon: 三LF删除均降分，全部保留并收紧边界：补负向词与否定/转折守卫，去中性强化词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 加模糊限定与转折尾守卫，扩充负向评估词表，收窄孤立褒义触发 |
| 新增 | `lf_neg_balance_twist` | CoverageSynthesizer | 负面簇0：净负分并转折加权，过滤局部否定。 |
| 新增 | `lf_pos_balance_twist` | CoverageSynthesizer | 正面簇0：正负净分+转折加权，瞄准剧作与观感。 |
| 新增 | `lf_neg_short_opinion_pattern` | CoverageSynthesizer | 负面短评：遗忘/浪费/不值一看/否定评价短语。 |
| 新增 | `lf_neg_insufficient_structure` | CoverageSynthesizer | 负面簇1/2：中庸不足、未达预期、停滞结构。 |
| 新增 | `lf_pos_praise_pattern_v2` | CoverageSynthesizer | 正面簇1/2：佳作、工艺、值得一看等赞语模式。 |
