# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1067 | 149 |
| LF 覆盖 | 2562 → 2890 | 294 → 355 |
| LF 新增 / 丢失覆盖 | 351 / 23 | 63 / 2 |
| 聚合输出 | 2529 → 2838 | 289 → 348 |
| 新增 / 丢失输出 | 371 / 62 | 65 / 6 |
| 预测变化样本 | 434 | 72 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 89 | 7 → 13 |
| 概率变化样本 | 451 | 77 |
| 最大概率差的均值 | 0.025422 | 0.034977 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.23% |
| 全量 Macro-F1 | 32.99% | 40.47% |

验证集：修复 60 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 35 | 4 |
| lf_neg_meandering_lexicon | 536 | 66 |
| lf_pos_style_craft_lexicon | 320 | 55 |
| lf_neg_understated_dismissal | 155 | 25 |
| lf_neg_craft_shortfall_pattern | 129 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae6dd431e1adf01548ec18a12b34751eedfad5015c420e510595f85a5bcd6967 | 8c765057c7ca6161fdbf01cf9b6aaca304706187fa90d68c21fbffbdb603920e |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 |
| simple_vote/weak_labels.csv | 66d05b3f8419938619299ef3e28c8d75f5d46bcba874efb1e4dbc2fcd4ac6d4e | 8af5263cccc94e977a040145be1dc005c17111ef8941592fc6305e2860b2fa04 |

</details>
