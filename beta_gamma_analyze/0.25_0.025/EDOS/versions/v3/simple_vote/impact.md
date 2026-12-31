# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1787 | 263 |
| LF 覆盖 | 1692 → 3095 | 259 → 453 |
| LF 新增 / 丢失覆盖 | 1458 / 55 | 207 / 13 |
| 聚合输出 | 1685 → 3072 | 258 → 453 |
| 新增 / 丢失输出 | 1460 / 73 | 208 / 13 |
| 预测变化样本 | 1533 | 221 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 23 | 1 → 1 |
| 概率变化样本 | 1533 | 221 |
| 最大概率差的均值 | 0.054750 | 0.055083 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 20.70% |
| 全量 Macro-F1 | 20.05% | 29.05% |

验证集：修复 182 · 退化 9 · 新增误标 26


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
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 8c4eba88e63e721275e63544321bdffcf59b30c55dcaaa8d13d7925f985919cd |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 6ac9f650f5c5ac8e55396da4285086e3ab5051c44952493164a7f0868fdf5b66 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | d1ff4bfd6a1b00507ee8582834ac153ca361c66b4165895fc218f794f450bed9 |

</details>
