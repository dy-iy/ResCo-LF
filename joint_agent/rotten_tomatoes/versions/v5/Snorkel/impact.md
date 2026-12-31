# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1077 | 139 |
| LF 覆盖 | 3583 → 3969 | 469 → 516 |
| LF 新增 / 丢失覆盖 | 418 / 32 | 51 / 4 |
| 聚合输出 | 3583 → 3969 | 469 → 516 |
| 新增 / 丢失输出 | 418 / 32 | 51 / 4 |
| 预测变化样本 | 527 | 69 |
| 类别翻转 | 77 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 135 → 215 | 18 → 29 |
| 概率变化样本 | 3318 | 439 |
| 最大概率差的均值 | 0.035173 | 0.039727 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.31% | 38.50% |
| 全量 Macro-F1 | 48.23% | 51.62% |

验证集：修复 45 · 退化 11 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_concessive_verdict | 204 | 32 |
| lf_negative_pace_slog | 653 | 92 |
| lf_negative_absence_deficit | 174 | 20 |
| lf_negative_dismissive_snark | 41 | 5 |
| lf_positive_performance_charisma | 150 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94dc56e60799358f003ccb0cb01fa57ba340f57d92200e08dc5212b4941e1d69 | d16caf01e4df1e06f082541d7062948dc205de9e32b9dcf1883361a54f3e06a3 |
| results/lf_votes.csv | 8334ec4459851f5fdd602ded9c3e772f0211d72a675708661193d34c2603aad5 | 1a86aadadffa1c928329882ce0f80750077118eac2e3e8e7327cdebb94f1f693 |
| Snorkel/weak_labels.csv | 19fe70e24b0026348be026248e0d62f5e89645f7b35f438c4acad05025897175 | 09d08b479c67e0f315decf90bc232b8cbc556281f6d14cd3e41fe8b44d464184 |

</details>
