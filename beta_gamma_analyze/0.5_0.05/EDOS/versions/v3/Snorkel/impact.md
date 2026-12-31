# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 820 | 144 |
| LF 覆盖 | 1692 → 2254 | 259 → 343 |
| LF 新增 / 丢失覆盖 | 609 / 47 | 102 / 18 |
| 聚合输出 | 1692 → 2254 | 259 → 343 |
| 新增 / 丢失输出 | 609 / 47 | 102 / 18 |
| 预测变化样本 | 696 | 124 |
| 类别翻转 | 40 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 115 | 1 → 16 |
| 概率变化样本 | 2293 | 360 |
| 最大概率差的均值 | 0.004658 | 0.006104 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 13.00% |
| 全量 Macro-F1 | 12.05% | 15.70% |

验证集：修复 68 · 退化 8 · 新增误标 38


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
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 01a053dfe4c04d69aadabef5d186060becfbeebec0d90e6d4dd40b90d82adac6 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 107395b4c025461273d289213b2727bf904c3e80343046dd0ae39e861e0a2e26 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | 2380b3cbf8395c39496e0d4b1dfa853ea1153757376e899dea65cf5da3da220c |

</details>
