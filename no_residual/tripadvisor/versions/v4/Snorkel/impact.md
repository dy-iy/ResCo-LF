# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1083 | 163 |
| LF 覆盖 | 10763 → 10949 | 1581 → 1606 |
| LF 新增 / 丢失覆盖 | 188 / 2 | 26 / 1 |
| 聚合输出 | 10763 → 10949 | 1581 → 1606 |
| 新增 / 丢失输出 | 188 / 2 | 26 / 1 |
| 预测变化样本 | 240 | 38 |
| 类别翻转 | 50 | 11 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 415 → 806 | 57 → 123 |
| 概率变化样本 | 7723 | 1137 |
| 最大概率差的均值 | 0.015397 | 0.015826 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.62% | 83.22% |
| 全量 Macro-F1 | 79.76% | 81.07% |

验证集：修复 17 · 退化 6 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_avoid_or_reject | 30 | 4 |
| lf_neg_health_safety_pattern | 608 | 93 |
| lf_neg_cleanliness_hazard_lex | 604 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2a3b93c09f316f2c6660afaf0b63501f032a0e9c1d558cb5355b1ddadb0adc1f | 1ebdc4560678b104eee81f8208cf7bd2b61a4c701dfef538cbdecf6e6ad1ba35 |
| results/lf_votes.csv | 667e465a70cdf3fdf6bfc2f0c793999f9d90b245a7d157e47926afd3f276f0b7 | a601ace68e9fd0aef041dbd0c402b22694a4984918bf2e882a1801ea924a65fa |
| Snorkel/weak_labels.csv | 2605b20bf3d4a6fc4b4b9082af89ec8f9dd1148aaf5d0f1082b11cf9bb06bfa5 | 1f5c689d05d1bfd506f29b60661a1a59ec723188aff91234611c06874e247d6b |

</details>
