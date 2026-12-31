# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 5329 | 696 |
| LF 覆盖 | 3397 → 6494 | 460 → 853 |
| LF 新增 / 丢失覆盖 | 3097 / 0 | 393 / 0 |
| 聚合输出 | 3397 → 6494 | 460 → 853 |
| 新增 / 丢失输出 | 3097 / 0 | 393 / 0 |
| 预测变化样本 | 3097 | 393 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 89 → 224 | 14 → 30 |
| 概率变化样本 | 5521 | 734 |
| 最大概率差的均值 | 0.017137 | 0.017813 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.90% | 57.87% |
| 全量 Macro-F1 | 35.55% | 52.15% |

验证集：修复 384 · 退化 0 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_apply_link_directive | 66 | 7 |
| lf_scam_apply_process_lex_balance | 52 | 5 |
| lf_scam_jobboard_template_fields | 12 | 2 |
| lf_non_scam_role_detail_balance | 5257 | 689 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a2522a9a22b4808255e1f3164e64bfc668777ce402a3728280db2a0596a6ed5d | cd134372fdf8b09ca4ba25415f331aafcd8ee5fb60f25cc79362a2070f2d6892 |
| results/lf_votes.csv | 54c1f1c5125a4912050cc0c02b2a19412a37f0feb1b4d732fd3e3c513a521032 | 144b5c7972a3c2e1ec097e7a73de313cd577a0ccde1e2898d0369f17189e2f5a |
| Snorkel/weak_labels.csv | 31dd00845e152c3f7f1431fe6b0c0fcc03c6cf4066e16539fefe196e2f70eb7d | ef1667e0cfbf72b301c46e4c5b70b2b8989ac55f077c3e673472f1681f350982 |

</details>
