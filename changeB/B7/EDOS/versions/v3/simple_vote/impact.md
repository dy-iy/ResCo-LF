# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1153 | 152 |
| LF 覆盖 | 1692 → 2415 | 259 → 341 |
| LF 新增 / 丢失覆盖 | 838 / 115 | 101 / 19 |
| 聚合输出 | 1685 → 2409 | 258 → 340 |
| 新增 / 丢失输出 | 840 / 116 | 101 / 19 |
| 预测变化样本 | 962 | 121 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 7 | 1 → 1 |
| 概率变化样本 | 963 | 121 |
| 最大概率差的均值 | 0.034595 | 0.030500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 16.20% |
| 全量 Macro-F1 | 20.05% | 32.24% |

验证集：修复 95 · 退化 12 · 新增误标 7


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
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 8b2bd8e5babd259ef9aa24331d46c48d4a48ca44314e30b0fd725c4ded7d2fa8 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | f62f5535a4a2e71de482558ac9b9fe5413dab18b9cd1459e8b15d75e90bc2992 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 8cfa3631cc77d963da64e8dfb1af9a87375c911a5a974ea8e36d347618038d49 |

</details>
