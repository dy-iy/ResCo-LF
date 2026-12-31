# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 829 | 130 |
| LF 覆盖 | 1692 → 2384 | 259 → 365 |
| LF 新增 / 丢失覆盖 | 708 / 16 | 110 / 4 |
| 聚合输出 | 1685 → 2362 | 258 → 362 |
| 新增 / 丢失输出 | 710 / 33 | 110 / 6 |
| 预测变化样本 | 745 | 116 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 23 | 1 → 3 |
| 概率变化样本 | 746 | 116 |
| 最大概率差的均值 | 0.026702 | 0.029000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 15.95% |
| 全量 Macro-F1 | 20.05% | 25.33% |

验证集：修复 81 · 退化 3 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 24 | 5 |
| lf_new_sexist_violent_hostility | 117 | 24 |
| lf_new_sexist_women_generalized_neg | 8 | 5 |
| lf_new_not_sexist_dating_advice | 679 | 97 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 671e49b9d8565772a400a9ae077c02a3508b9ff8c2f2985415cca9238ef7e759 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 68835cbc2645570d9d1693617126f46310fd10371ea8de0fe9e2dff8f09cd043 |

</details>
