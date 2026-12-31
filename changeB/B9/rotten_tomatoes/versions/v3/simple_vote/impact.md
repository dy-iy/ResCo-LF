# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1145 | 154 |
| LF 覆盖 | 2532 → 2970 | 291 → 364 |
| LF 新增 / 丢失覆盖 | 441 / 3 | 73 / 0 |
| 聚合输出 | 2508 → 2914 | 287 → 353 |
| 新增 / 丢失输出 | 443 / 37 | 75 / 9 |
| 预测变化样本 | 481 | 84 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 31 → 74 | 5 → 14 |
| 概率变化样本 | 490 | 85 |
| 最大概率差的均值 | 0.028354 | 0.038889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.89% |
| 全量 Macro-F1 | 32.99% | 41.31% |

验证集：修复 69 · 退化 3 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 31 | 2 |
| lf_neg_balance_twist | 637 | 79 |
| lf_pos_balance_twist | 322 | 44 |
| lf_neg_short_opinion_pattern | 133 | 17 |
| lf_neg_insufficient_structure | 82 | 12 |
| lf_pos_praise_pattern_v2 | 28 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 218bdbddc266b917f4157328e1c7b54857fa79558d4642ae7be00e09a6f22e6c | 95a937a447f71cb434fa4d827979ced97fcc7b83eee26d87003f5712fe6c1931 |
| results/lf_votes.csv | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d | 78ad407f60764b8a3e6fca09b0e33babadaff50ba449fbe57cc5a706369f164f |
| simple_vote/weak_labels.csv | d328eaf5e229b39b76a97c27c6167c25c192447f84fa10583ae7865e385d3e9b | 604a10f1b27ed84bd0c04eb32b7b8091b455a8b1046bb7d9e982f0e531ecbb32 |

</details>
