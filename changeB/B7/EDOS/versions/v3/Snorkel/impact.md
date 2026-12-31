# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1153 | 152 |
| LF 覆盖 | 1692 → 2415 | 259 → 341 |
| LF 新增 / 丢失覆盖 | 838 / 115 | 101 / 19 |
| 聚合输出 | 1692 → 2415 | 259 → 341 |
| 新增 / 丢失输出 | 838 / 115 | 101 / 19 |
| 预测变化样本 | 1212 | 161 |
| 类别翻转 | 259 | 41 |
| 投票未变但聚合预测变化 | 125 | 16 |
| LF 冲突 | 7 → 7 | 1 → 1 |
| 概率变化样本 | 2526 | 359 |
| 最大概率差的均值 | 0.018790 | 0.018624 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 12.20% |
| 全量 Macro-F1 | 12.05% | 19.46% |

验证集：修复 57 · 退化 13 · 新增误标 85


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 134 | 16 |
| lf_not_sexist_citation_context | 54 | 10 |
| lf_sx_miso_context_lex | 872 | 115 |
| lf_sx_general_women_negative | 30 | 5 |
| lf_ns_men_or_casual_advice | 82 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 6e43a4f1b5331c8e64f4b034b46a2e0c79342e71bc6b298facc8f8da25c6672d |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | f62f5535a4a2e71de482558ac9b9fe5413dab18b9cd1459e8b15d75e90bc2992 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | ed08f34a46fe6b26b4f4b6dcebe80e4724bdb04bd382d3262eee1cf9fd7b0842 |

</details>
