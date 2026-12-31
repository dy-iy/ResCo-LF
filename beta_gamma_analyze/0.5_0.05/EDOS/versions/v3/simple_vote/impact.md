# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 820 | 144 |
| LF 覆盖 | 1692 → 2254 | 259 → 343 |
| LF 新增 / 丢失覆盖 | 609 / 47 | 102 / 18 |
| 聚合输出 | 1685 → 2149 | 258 → 327 |
| 新增 / 丢失输出 | 602 / 138 | 100 / 31 |
| 预测变化样本 | 743 | 131 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 115 | 1 → 16 |
| 概率变化样本 | 752 | 131 |
| 最大概率差的均值 | 0.026827 | 0.032750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 13.55% |
| 全量 Macro-F1 | 20.05% | 24.48% |

验证集：修复 51 · 退化 21 · 新增误标 49


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 61 | 22 |
| lf_sexist_generalized_women_contempt | 72 | 18 |
| lf_sexist_violent_threat_female | 442 | 67 |
| lf_sexist_dehumanizing_description | 104 | 19 |
| lf_not_sexist_gender_discussion | 176 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 726e548de53b52b450c64da4994b2078eb32d7ff2f7fe6cd7b1dffca0b97d006 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 107395b4c025461273d289213b2727bf904c3e80343046dd0ae39e861e0a2e26 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | fe4595fe8cdfda1163caae9f3d8525e48e507ceec8c0fe3edc2d4c81a52d287c |

</details>
