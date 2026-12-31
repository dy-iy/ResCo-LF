# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9561 | 1198 |
| LF 覆盖 | 10345 → 13445 | 1293 → 1683 |
| LF 新增 / 丢失覆盖 | 3296 / 196 | 419 / 29 |
| 聚合输出 | 10066 → 12971 | 1251 → 1620 |
| 新增 / 丢失输出 | 3389 / 484 | 437 / 68 |
| 预测变化样本 | 3943 | 511 |
| 类别翻转 | 70 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 1027 | 72 → 131 |
| 概率变化样本 | 4273 | 551 |
| 最大概率差的均值 | 0.100951 | 0.103441 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 53.72% |
| 全量 Macro-F1 | 57.56% | 63.60% |

验证集：修复 301 · 退化 49 · 新增误标 142


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 750 | 111 |
| lf_pos_tail_resolution | 7526 | 952 |
| lf_neg_negated_praise | 1118 | 146 |
| lf_pos_aspect_praise | 3603 | 427 |
| lf_neg_expectation_letdown | 273 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 2b41fd428c4853d0d69219802d3821999dcf0f23ec324fa61496c8db3558e88b |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | d12981b831e9be3b807443f15de91f9d5ab5c92e2d00cefc5b3b2edc53149a05 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 7e0cd255461049aa81a6e44897d5232cda9011dbb480e2d3ab8bcb1139ea0b72 |

</details>
