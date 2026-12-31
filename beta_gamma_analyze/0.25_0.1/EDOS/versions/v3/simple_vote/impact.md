# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 743 | 126 |
| LF 覆盖 | 1692 → 2244 | 259 → 353 |
| LF 新增 / 丢失覆盖 | 580 / 28 | 97 / 3 |
| 聚合输出 | 1685 → 2232 | 258 → 349 |
| 新增 / 丢失输出 | 584 / 37 | 97 / 6 |
| 预测变化样本 | 622 | 104 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 14 | 1 → 4 |
| 概率变化样本 | 623 | 104 |
| 最大概率差的均值 | 0.022244 | 0.026250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 15.75% |
| 全量 Macro-F1 | 20.05% | 29.85% |

验证集：修复 77 · 退化 3 · 新增误标 21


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
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 0997bd257620af46d9f74046c2455ac52ff4bacced93810828e3ee51b9b4dbe3 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 7b725e363dd7ea1ab75a8fc2dacabc1ea7b5d691d02504aecbbf5a95dc6d564b |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 4e91eb74a22023df9617973ec59cf45fa339bac85eacfa2baf557d46b5842bb4 |

</details>
