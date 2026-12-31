# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 重点补negative：失实/强负词+三条语篇净极性(全篇/转折后/设施失败)；PrecisionSurgeon: 收紧局部好评边界并以强负面词抑制混合差评误报

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_net_lexicon_tail` | CoverageSynthesizer | 全篇净极性，否定翻转+尾段加权，覆盖长文整体差评 |
