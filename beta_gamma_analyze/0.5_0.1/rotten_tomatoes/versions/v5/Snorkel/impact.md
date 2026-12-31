# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1883 | 221 |
| LF 覆盖 | 2890 → 3833 | 355 → 465 |
| LF 新增 / 丢失覆盖 | 943 / 0 | 110 / 0 |
| 聚合输出 | 2890 → 3833 | 355 → 465 |
| 新增 / 丢失输出 | 943 / 0 | 110 / 0 |
| 预测变化样本 | 1043 | 121 |
| 类别翻转 | 100 | 11 |
| 投票未变但聚合预测变化 | 1 | 1 |
| LF 冲突 | 89 → 229 | 13 → 29 |
| 概率变化样本 | 3427 | 415 |
| 最大概率差的均值 | 0.064004 | 0.060595 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.61% | 33.99% |
| 全量 Macro-F1 | 40.93% | 47.32% |

验证集：修复 77 · 退化 9 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_contrast_turn_lexicon | 1344 | 153 |
| lf_pos_fun_delight_pattern | 357 | 43 |
| lf_neg_harsh_quality_pattern | 213 | 28 |
| lf_pos_warm_craft_balance | 41 | 6 |
| lf_neg_disconnect_boredom_pattern | 42 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f8a00b3158da489e7d2865d6939550908d64a5b3bb2496ad95e2ed24beedcccd | 7a6b87c03c14d8a26079f6cce8758daca34b0e2de0fa1f4cc64019a38c41eba6 |
| results/lf_votes.csv | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 | 8e5a1d7d264c8cca6aa57d0c5c09c0d09209a4fc8911e6784a761b560a0fc9d1 |
| Snorkel/weak_labels.csv | 6c514e23cd881b5d2f302e5a3b05c70a46779b37f6f559d20ea9ee52622f6cef | a20fc7a35d0b86a50876499531a93cbb0ea0b24c5df1564b9711f6e743291413 |

</details>
