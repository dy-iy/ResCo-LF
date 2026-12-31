# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 两类召回均低；补语篇净极性、明确贬损与力荐模式、转折后段结构判别。；PrecisionSurgeon: 用更通用的比较、否定、后置负面语境守卫收紧三条 LF，减少误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 过滤 than/nor/too-to-be、自指动词及后置负面语境 |
| 新增 | `lf_lb_positive_praise_net` | CoverageSynthesizer | 正向语篇净极性，转折后段加权并处理否定翻转 |
| 新增 | `lf_lb_negative_pan_net` | CoverageSynthesizer | 负向贬损词净值，强贬损优先并加权转折后段 |
| 新增 | `lf_struct_contrast_flip_balance` | CoverageSynthesizer | but/though转折后段定调，实现正负互补覆盖 |
| 新增 | `lf_pat_positive_strong_endorse` | CoverageSynthesizer | 强力推荐与精良制作短语补正类高精度 |
