# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 97 | 21 |
| LF 覆盖 | 6494 → 6487 | 853 → 857 |
| LF 新增 / 丢失覆盖 | 7 / 14 | 5 / 1 |
| 聚合输出 | 6494 → 6487 | 853 → 857 |
| 新增 / 丢失输出 | 7 / 14 | 5 / 1 |
| 预测变化样本 | 27 | 7 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 224 → 222 | 30 → 27 |
| 概率变化样本 | 229 | 42 |
| 最大概率差的均值 | 0.000815 | 0.002522 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.87% | 58.01% |
| 全量 Macro-F1 | 52.15% | 53.10% |

验证集：修复 4 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_non_scam_team_culture_lex | 80 | 15 |
| lf_scam_income_scheme_lex_balance | 13 | 4 |
| lf_scam_hype_no_requirements_struct | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cd134372fdf8b09ca4ba25415f331aafcd8ee5fb60f25cc79362a2070f2d6892 | 72099760bfb5de2c8d1a45d31b5bf68ccbf7b1e3f4e94cd13e28f43a1554ca14 |
| results/lf_votes.csv | 144b5c7972a3c2e1ec097e7a73de313cd577a0ccde1e2898d0369f17189e2f5a | 7b1f54aab412a5e407e9621999f3c83d8b4fd449e248d9b3bb6546806fab4de4 |
| Snorkel/weak_labels.csv | ef1667e0cfbf72b301c46e4c5b70b2b8989ac55f077c3e673472f1681f350982 | 4db506d382d6650ffcd747daa5e4c24acad8fbfa9a872161c14e463cbda10ded |

</details>
