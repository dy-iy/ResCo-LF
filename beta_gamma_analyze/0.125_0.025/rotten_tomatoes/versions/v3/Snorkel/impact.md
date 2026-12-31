# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1120 | 152 |
| LF 覆盖 | 2539 → 2988 | 292 → 368 |
| LF 新增 / 丢失覆盖 | 449 / 0 | 76 / 0 |
| 聚合输出 | 2539 → 2988 | 292 → 368 |
| 新增 / 丢失输出 | 449 / 0 | 76 / 0 |
| 预测变化样本 | 490 | 79 |
| 类别翻转 | 41 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 102 | 5 → 10 |
| 概率变化样本 | 2810 | 348 |
| 最大概率差的均值 | 0.039010 | 0.043835 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 27.23% |
| 全量 Macro-F1 | 33.15% | 38.85% |

验证集：修复 59 · 退化 2 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_balance | 660 | 87 |
| lf_neg_fail_constructions | 138 | 24 |
| lf_pos_qualified_works | 85 | 21 |
| lf_neg_lex_balance_tail | 225 | 21 |
| lf_neg_negation_quality | 55 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | 45b8f7e1aff67277c53a206b948aed531e4825932bb8b49813071e1d17083687 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 92041c37021b59c7ed4c18aea4a46a421f064e6134732d9e23b6ccdd0eb64b01 |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | bb258d24ca806b4f6e0ef8994b5b95de627f41a1d13a1d52df14336db29291e8 |

</details>
