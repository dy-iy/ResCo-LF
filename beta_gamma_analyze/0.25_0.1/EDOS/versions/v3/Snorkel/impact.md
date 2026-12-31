# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 743 | 126 |
| LF 覆盖 | 1692 → 2244 | 259 → 353 |
| LF 新增 / 丢失覆盖 | 580 / 28 | 97 / 3 |
| 聚合输出 | 1692 → 2244 | 259 → 353 |
| 新增 / 丢失输出 | 580 / 28 | 97 / 3 |
| 预测变化样本 | 708 | 118 |
| 类别翻转 | 100 | 18 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 7 → 14 | 1 → 4 |
| 概率变化样本 | 2166 | 335 |
| 最大概率差的均值 | 0.010289 | 0.011738 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 12.40% |
| 全量 Macro-F1 | 12.05% | 16.72% |

验证集：修复 49 · 退化 1 · 新增误标 66


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 39 | 5 |
| lf_sexist_slur_targeted_gender | 512 | 76 |
| lf_sexist_women_derog_generalization | 58 | 14 |
| lf_not_sexist_personal_gender_stance | 60 | 14 |
| lf_sexist_dehumanize_violence | 92 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | bf91251cf3b43b0901ef4fac0b2f81215356d4acf0f55fa3abb65b8fa8bfeabb |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 7b725e363dd7ea1ab75a8fc2dacabc1ea7b5d691d02504aecbbf5a95dc6d564b |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | 930f7d255c06a76d5f35166f3025f5d8c37e829df15f33ab8607dc2da706e90a |

</details>
