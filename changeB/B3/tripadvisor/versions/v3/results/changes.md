# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面残差：极性词尾段加权、服务投诉、卫生条件、性价比欺骗、结论判定模式；PrecisionSurgeon: 正类LF加负面语境守卫并可删；修复词典匹配边界与否定计分。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 增加整体负面信号守卫，避免员工好评翻转负评 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改词边界匹配、否定前缀、重叠词计分并降低尾部权重 |
| 新增 | `lf_neg_verdict_tail_lex` | CoverageSynthesizer | 对长评论的负面词做尾段与转折后加权，覆盖多簇负面残余 |
