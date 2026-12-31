# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1067 | 149 |
| LF 覆盖 | 2562 → 2890 | 294 → 355 |
| LF 新增 / 丢失覆盖 | 351 / 23 | 63 / 2 |
| 聚合输出 | 2562 → 2890 | 294 → 355 |
| 新增 / 丢失输出 | 351 / 23 | 63 / 2 |
| 预测变化样本 | 458 | 73 |
| 类别翻转 | 84 | 8 |
| 投票未变但聚合预测变化 | 12 | 2 |
| LF 冲突 | 40 → 89 | 7 → 13 |
| 概率变化样本 | 2736 | 338 |
| 最大概率差的均值 | 0.050476 | 0.056892 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.97% | 27.61% |
| 全量 Macro-F1 | 33.29% | 40.93% |

验证集：修复 63 · 退化 3 · 新增误标 8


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
| Snorkel/metrics.json | b9e5caa8f6541464c6de813850e842c8569b0333e8c54a063dbe2fc7f8e8436c | f8a00b3158da489e7d2865d6939550908d64a5b3bb2496ad95e2ed24beedcccd |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 |
| Snorkel/weak_labels.csv | b376075691bfd2496c0853839870af97de32969f71656f48f89398f6afc56fdb | 6c514e23cd881b5d2f302e5a3b05c70a46779b37f6f559d20ea9ee52622f6cef |

</details>
