# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1787 | 263 |
| LF 覆盖 | 1692 → 3095 | 259 → 453 |
| LF 新增 / 丢失覆盖 | 1458 / 55 | 207 / 13 |
| 聚合输出 | 1692 → 3095 | 259 → 453 |
| 新增 / 丢失输出 | 1458 / 55 | 207 / 13 |
| 预测变化样本 | 1604 | 241 |
| 类别翻转 | 91 | 21 |
| 投票未变但聚合预测变化 | 67 | 18 |
| LF 冲突 | 7 → 23 | 1 → 1 |
| 概率变化样本 | 3065 | 449 |
| 最大概率差的均值 | 0.024294 | 0.024671 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 19.50% |
| 全量 Macro-F1 | 12.05% | 24.40% |

验证集：修复 199 · 退化 9 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 65 | 16 |
| lf_not_sexist_pragmatic_lexicon | 1647 | 234 |
| lf_sexist_violent_dehumanize | 66 | 9 |
| lf_sexist_generalized_derogation | 30 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | ba66bfa431907e0a98877a47b10fed783dd95a89ad8306c885a1847595795bb9 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 6ac9f650f5c5ac8e55396da4285086e3ab5051c44952493164a7f0868fdf5b66 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | e6993fda573e2632f64f778d69bca3f15455b4aae12816fa22fae06c566d813b |

</details>
