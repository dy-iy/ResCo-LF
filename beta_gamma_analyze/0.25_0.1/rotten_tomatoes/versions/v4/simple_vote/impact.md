# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1697 | 219 |
| LF 覆盖 | 2794 → 3425 | 338 → 426 |
| LF 新增 / 丢失覆盖 | 631 / 0 | 88 / 0 |
| 聚合输出 | 2727 → 3333 | 329 → 417 |
| 新增 / 丢失输出 | 649 / 43 | 91 / 3 |
| 预测变化样本 | 692 | 95 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 99 → 170 | 12 → 20 |
| 概率变化样本 | 737 | 98 |
| 最大概率差的均值 | 0.040977 | 0.044444 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.45% | 31.55% |
| 全量 Macro-F1 | 38.31% | 44.32% |

验证集：修复 68 · 退化 3 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_residual_lexicon_v2 | 1059 | 134 |
| lf_neg_residual_lexicon_v3 | 364 | 50 |
| lf_pos_endorsement_pattern | 114 | 19 |
| lf_neg_predictable_cliche | 250 | 30 |
| lf_neg_goes_nowhere_pattern | 57 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c07bc58a22027bb283e466359a8655c7455063c639ff8ea96a32314f2cf8344d | d3a347de9ee14153ef912ab1612d523c30df0af5afa3bd6c0a8a52a8162c7508 |
| results/lf_votes.csv | c94a41255cc4c99295c3473a9574586b42b8f6b08b77abceae04ece65fd96857 | ea5a19e28459387c27446f165f69284ed4648980fb05051501f5859fe29a6585 |
| simple_vote/weak_labels.csv | 51baa382bcd0a9680738de3e9b4b574155619fbfacca51498693689a081d193e | 6a90211899dd51eb6cf1d8594c20d3ada6b09dae2e935fc287ca0132def2d564 |

</details>
