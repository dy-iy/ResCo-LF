# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1166 | 172 |
| LF 覆盖 | 10723 → 10763 | 1574 → 1581 |
| LF 新增 / 丢失覆盖 | 182 / 142 | 27 / 20 |
| 聚合输出 | 10723 → 10763 | 1574 → 1581 |
| 新增 / 丢失输出 | 182 / 142 | 27 / 20 |
| 预测变化样本 | 500 | 70 |
| 类别翻转 | 176 | 23 |
| 投票未变但聚合预测变化 | 58 | 10 |
| LF 冲突 | 483 → 415 | 74 → 57 |
| 概率变化样本 | 8049 | 1198 |
| 最大概率差的均值 | 0.032676 | 0.033047 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.91% | 82.62% |
| 全量 Macro-F1 | 75.92% | 79.76% |

验证集：修复 35 · 退化 22 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_overall_lexicon | 204 | 28 |
| lf_neg_value_service_phrase | 158 | 28 |
| lf_neg_experience_net_lexicon | 614 | 91 |
| lf_neg_tail_verdict_balance | 509 | 78 |
| lf_neg_service_management_lexicon | 251 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94ae5657b5304b8b3a6577ea3ff35d73fee2421befa6a4172683af8c620ea507 | 2a3b93c09f316f2c6660afaf0b63501f032a0e9c1d558cb5355b1ddadb0adc1f |
| results/lf_votes.csv | 7e77eeea85af1001f146e406b92fcf439bdfe21c54c436c761d05cfbbbfaffe8 | 667e465a70cdf3fdf6bfc2f0c793999f9d90b245a7d157e47926afd3f276f0b7 |
| Snorkel/weak_labels.csv | 3b97b169306eaf4b5a90fdb466204e6cb2b2f7fea3eb639611daabb38f12e90e | 2605b20bf3d4a6fc4b4b9082af89ec8f9dd1148aaf5d0f1082b11cf9bb06bfa5 |

</details>
