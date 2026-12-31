# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: Negative召回低，主打负向净极性词典与结尾结论结构，辅以正向词典；PrecisionSurgeon: 补否定前置窗、后置否定与尾部转正守卫，收紧三处高误伤边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_lexicon_balance` | CoverageSynthesizer | 负向语篇净极性含尾部加权，扣正向词，覆盖各负向残差簇 |
