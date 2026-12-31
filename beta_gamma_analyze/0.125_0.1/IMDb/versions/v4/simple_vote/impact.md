# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4584 | 587 |
| LF 覆盖 | 13445 → 14177 | 1683 → 1787 |
| LF 新增 / 丢失覆盖 | 732 / 0 | 104 / 0 |
| 聚合输出 | 12971 → 13587 | 1620 → 1714 |
| 新增 / 丢失输出 | 899 / 283 | 124 / 30 |
| 预测变化样本 | 1214 | 159 |
| 类别翻转 | 32 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1027 → 1449 | 131 → 174 |
| 概率变化样本 | 1621 | 207 |
| 最大概率差的均值 | 0.030156 | 0.030961 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.72% | 58.00% |
| 全量 Macro-F1 | 63.60% | 68.10% |

验证集：修复 115 · 退化 8 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_neg_aspect_critique_balance | 1908 | 250 |
| lf_neg_personal_dislike_verdict | 1108 | 147 |
| lf_neg_tail_balance_v2 | 1399 | 204 |
| lf_pos_positive_surprise | 195 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2b41fd428c4853d0d69219802d3821999dcf0f23ec324fa61496c8db3558e88b | 9609d14d49aec3f220661c4eff690a946cb23dd004685c8c918bf7b5af98b6e3 |
| results/lf_votes.csv | d12981b831e9be3b807443f15de91f9d5ab5c92e2d00cefc5b3b2edc53149a05 | bd7e7910c38b1c6d8b102f93030573ff3432097632a59e072af1b3cddda59b56 |
| simple_vote/weak_labels.csv | 7e0cd255461049aa81a6e44897d5232cda9011dbb480e2d3ab8bcb1139ea0b72 | 1dc930416b3e4854357da6d6c9d276ec577e34b93749d83913aa17e923193a04 |

</details>
