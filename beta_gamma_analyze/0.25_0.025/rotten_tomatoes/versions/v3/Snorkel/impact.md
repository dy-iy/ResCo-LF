# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1062 | 146 |
| LF 覆盖 | 2539 → 3059 | 292 → 374 |
| LF 新增 / 丢失覆盖 | 520 / 0 | 82 / 0 |
| 聚合输出 | 2539 → 3059 | 292 → 374 |
| 新增 / 丢失输出 | 520 / 0 | 82 / 0 |
| 预测变化样本 | 539 | 85 |
| 类别翻转 | 19 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 91 | 5 → 16 |
| 概率变化样本 | 2877 | 354 |
| 最大概率差的均值 | 0.033925 | 0.039964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 28.64% |
| 全量 Macro-F1 | 33.15% | 41.51% |

验证集：修复 74 · 退化 2 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_praise | 500 | 70 |
| lf_neg_dismissive_phrase | 217 | 35 |
| lf_neg_craft_balance | 249 | 28 |
| lf_pos_works_delivers | 114 | 13 |
| lf_neg_concessive_but | 37 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | bf7dd09db11ce71f53db83077fc7f41b2bd47148b64d4bb36cdd701d3b759df7 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 9db6e17d0908e3fccca9d60bb3aa759c6b2441f57c46b16e31d26f66ad38c454 |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | ee6c432f9999d5d7b87ad416727bc494379300416a47373aee92590efff431d2 |

</details>
