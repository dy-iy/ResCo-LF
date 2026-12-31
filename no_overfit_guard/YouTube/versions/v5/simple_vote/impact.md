# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 478 | 58 |
| LF 覆盖 | 990 → 1232 | 97 → 113 |
| LF 新增 / 丢失覆盖 | 242 / 0 | 16 / 0 |
| 聚合输出 | 977 → 1214 | 96 → 113 |
| 新增 / 丢失输出 | 242 / 5 | 17 / 0 |
| 预测变化样本 | 247 | 17 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 24 | 1 → 1 |
| 概率变化样本 | 249 | 17 |
| 最大概率差的均值 | 0.073497 | 0.068056 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.17% | 93.33% |
| 全量 Macro-F1 | 88.11% | 96.20% |

验证集：修复 17 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_benign_no_promo | 372 | 43 |
| lf_commercial_numeric_solicit | 94 | 11 |
| lf_obfuscated_or_spaced_url | 3 | 5 |
| lf_opinion_stance_no_promo | 10 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 82701ed9f8e2f3a2f8d8482e732862e38caf771e7042abf143ce48fe5bdea115 | bec5863b67d0739c4b86aacee9fd43b3e2a3c53ea7acc5e2058edd5a6e099ae4 |
| results/lf_votes.csv | 2fbaaf19e7c4095b9b63b245ed481eaeb97a562693ac4a5d2fd2c359547e8d5b | 6c3976a42f443b0a1810578af90723ead8c9f878100b44113afe595a84c4df2f |
| simple_vote/weak_labels.csv | 0d7fd0bcb646aebb7be6d66b14df984cff79ad098b8afd45f6d0b1b5e6097bfc | 0f76a36fe6dc38f7c9d9acf4473dde0214cc2f19283ee4a5575e8a2f630a5682 |

</details>
