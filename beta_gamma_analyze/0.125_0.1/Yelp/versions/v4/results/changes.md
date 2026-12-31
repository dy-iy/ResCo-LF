# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面混合长评(好餐差服务/投诉账单/尾部负评)与正面短评热情，净极性加权+模式互补。；PrecisionSurgeon: 收紧三 LF 的否定、转折与反讽边界，保留高精度覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 补强转折与否定结论守卫，保留正向覆盖 |
| 新增 | `lf_pos_short_enthusiasm` | CoverageSynthesizer | 短中评高感叹+≥3正向词且少负面，覆盖正面cluster1/2热情短评 |
| 新增 | `lf_pos_consensus_good` | CoverageSynthesizer | 无负面时多个共识好评短语或极短好评，覆盖正面cluster0/2 |
| 新增 | `lf_neg_final_verdict_lexicon` | CoverageSynthesizer | 尾部38%加权负评+不回访/不推荐/不买账结语，覆盖转折长评负面 |
| 新增 | `lf_neg_goodfood_badservice` | CoverageSynthesizer | 食物好评但服务差：服务负面+永不回头，覆盖负面cluster0/2混合长评 |
