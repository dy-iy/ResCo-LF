# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增5条正负互补规则，并收紧3条问题LF边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_critical_pan` | JointAgent | 仅保留影片评价语境，排除事件/awful lot |
| 新增 | `lf_positive_lexicon_balance` | JointAgent | 正向词净极性评分，正负词净差 |
| 新增 | `lf_negative_lexicon_balance` | JointAgent | 负向词净极性评分，转折后总结加权 |
| 新增 | `lf_negative_too_more_contrast` | JointAgent | 识别too/more/neither负向比较 |
| 新增 | `lf_negative_execution_failure` | JointAgent | 识别执行失败、无价值等负向表达 |
