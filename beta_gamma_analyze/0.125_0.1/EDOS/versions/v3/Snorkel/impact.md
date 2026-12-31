# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 112 | 37 |
| LF 覆盖 | 1692 → 1711 | 259 → 267 |
| LF 新增 / 丢失覆盖 | 53 / 34 | 19 / 11 |
| 聚合输出 | 1692 → 1711 | 259 → 267 |
| 新增 / 丢失输出 | 53 / 34 | 19 / 11 |
| 预测变化样本 | 105 | 33 |
| 类别翻转 | 18 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 1 → 2 |
| 概率变化样本 | 1572 | 247 |
| 最大概率差的均值 | 0.001469 | 0.002997 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 10.15% |
| 全量 Macro-F1 | 12.05% | 12.62% |

验证集：修复 10 · 退化 7 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 43 | 15 |
| lf_sexist_generalization_lexicon | 58 | 19 |
| lf_sexist_violence_dehumanization | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 600635ead944a3529a72596fccb6907de044c18dd9f3ee7484adf295761f0c55 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | e8db4ee788ebf67a4912c48ce623b055af07b0a0e61865d641c684cf8524261b |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | fb83acddbcd964261d56317f9ec10bdba69919271c9910b36d4228090c7ef435 |

</details>
