# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1883 | 221 |
| LF 覆盖 | 2890 → 3833 | 355 → 465 |
| LF 新增 / 丢失覆盖 | 943 / 0 | 110 / 0 |
| 聚合输出 | 2838 → 3687 | 348 → 449 |
| 新增 / 丢失输出 | 954 / 105 | 113 / 12 |
| 预测变化样本 | 1062 | 125 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 89 → 229 | 13 → 29 |
| 概率变化样本 | 1107 | 132 |
| 最大概率差的均值 | 0.062597 | 0.058451 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.23% | 33.80% |
| 全量 Macro-F1 | 40.47% | 47.54% |

验证集：修复 79 · 退化 9 · 新增误标 34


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
| simple_vote/metrics.json | 8c765057c7ca6161fdbf01cf9b6aaca304706187fa90d68c21fbffbdb603920e | bcbc827dcb854ffdfb8140aedbf9dd210ff43545cb89edbab5187f952d2fb2db |
| results/lf_votes.csv | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 | 8e5a1d7d264c8cca6aa57d0c5c09c0d09209a4fc8911e6784a761b560a0fc9d1 |
| simple_vote/weak_labels.csv | 8af5263cccc94e977a040145be1dc005c17111ef8941592fc6305e2860b2fa04 | cea592a8bd1dfbc98ac2dca3d2f716d4d62cccdf678a95ecfe6feb17cebca5e5 |

</details>
