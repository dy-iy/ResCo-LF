# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10101 | 1270 |
| LF 覆盖 | 10345 → 12919 | 1293 → 1630 |
| LF 新增 / 丢失覆盖 | 2780 / 206 | 365 / 28 |
| 聚合输出 | 10345 → 12919 | 1293 → 1630 |
| 新增 / 丢失输出 | 2780 / 206 | 365 / 28 |
| 预测变化样本 | 3504 | 454 |
| 类别翻转 | 518 | 61 |
| 投票未变但聚合预测变化 | 76 | 16 |
| LF 冲突 | 487 → 971 | 72 → 117 |
| 概率变化样本 | 11443 | 1442 |
| 最大概率差的均值 | 0.130667 | 0.134522 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.72% | 56.68% |
| 全量 Macro-F1 | 58.42% | 68.49% |

验证集：修复 338 · 退化 39 · 新增误标 88


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 634 | 93 |
| lf_neg_lowquality_balance | 4356 | 554 |
| lf_pos_quality_balance | 5290 | 632 |
| lf_neg_abandon_viewing | 375 | 56 |
| lf_neg_expectation_reversal | 550 | 82 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bead5b5183416eb63981e51fddd491a115327d4023794ff327d5709c2496505c | fd6be029d4c8a051d93052d727a5b7c27017c8d3afe8ed04d5baff3648463bf5 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 4c9aca50be6e749c4e6e8d08f72debe71656c2920408ed1ef8e2c1916eb16b0e |
| Snorkel/weak_labels.csv | 7e957174c8197a778486f42a7c4ea55bd8541082020e12a12263c155779284c5 | a937ae9f3adbc44ca6153aa0e6bfa1039721576ad4a0b48ea5dca9e040752e15 |

</details>
