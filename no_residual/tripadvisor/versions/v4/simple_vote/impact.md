# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1083 | 163 |
| LF 覆盖 | 10763 → 10949 | 1581 → 1606 |
| LF 新增 / 丢失覆盖 | 188 / 2 | 26 / 1 |
| 聚合输出 | 10466 → 10451 | 1545 → 1535 |
| 新增 / 丢失输出 | 258 / 273 | 31 / 41 |
| 预测变化样本 | 554 | 80 |
| 类别翻转 | 23 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 415 → 806 | 57 → 123 |
| 概率变化样本 | 703 | 106 |
| 最大概率差的均值 | 0.024017 | 0.025556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.58% | 80.98% |
| 全量 Macro-F1 | 79.83% | 82.35% |

验证集：修复 31 · 退化 42 · 新增误标 8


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
| simple_vote/metrics.json | 78cb8c39b5b94ed2ddb2a43110604eea05fef907b6aae0738d0dc00cffc6702f | 643934e1f7cccd07ce1e448c60404a69727a3ccb51ff29ada5bf26fbd90b53cb |
| results/lf_votes.csv | 667e465a70cdf3fdf6bfc2f0c793999f9d90b245a7d157e47926afd3f276f0b7 | a601ace68e9fd0aef041dbd0c402b22694a4984918bf2e882a1801ea924a65fa |
| simple_vote/weak_labels.csv | 57bf2ede0a055fe466120119fc30e8f8d10b2918214054d2f82b8f463f0e63f8 | 4fdf1e5c36c52a1792f7f594c9d08c6e2519be54584f8d5c81e3e20d64023492 |

</details>
