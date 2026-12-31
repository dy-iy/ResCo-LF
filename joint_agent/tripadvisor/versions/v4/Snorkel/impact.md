# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1086 | 176 |
| LF 覆盖 | 10816 → 10932 | 1582 → 1601 |
| LF 新增 / 丢失覆盖 | 116 / 0 | 19 / 0 |
| 聚合输出 | 10816 → 10932 | 1582 → 1601 |
| 新增 / 丢失输出 | 116 / 0 | 19 / 0 |
| 预测变化样本 | 176 | 34 |
| 类别翻转 | 60 | 15 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1265 → 1567 | 188 → 231 |
| 概率变化样本 | 3369 | 533 |
| 最大概率差的均值 | 0.010093 | 0.011525 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.20% | 81.53% |
| 全量 Macro-F1 | 81.28% | 81.58% |

验证集：修复 15 · 退化 9 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_booking_charge_conflict | 554 | 96 |
| lf_neg_strong_lexicon_balance | 341 | 54 |
| lf_neg_noise_parking_disturbance | 276 | 45 |
| lf_neg_star_expectation_gap | 100 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2d5ecf1a15ec841a8d6ef4571b80ea87f82b32aa3eef310a2a375d93cf8a41d3 | 3692d647ae477d9a009c7b68978329bbb9825c41712f2ae4f97b1ab956cf90f5 |
| results/lf_votes.csv | b458d1b17cb0a352a251c99244e67e8e4d9912b494f3e6c7ccd10164e838a0bc | 0ec5dde20173a3a7253be052bc886918f2f332bd86f6d22bd651bfebf34fb99f |
| Snorkel/weak_labels.csv | ad8b09672b7aa780446b60038d8199ad9a2a652e75cfcae25501a1d9849d2dbf | 24d6892e02848d6ce32f16cc0fe70891339b55d7c3c05baa0b9d66878e840bc2 |

</details>
