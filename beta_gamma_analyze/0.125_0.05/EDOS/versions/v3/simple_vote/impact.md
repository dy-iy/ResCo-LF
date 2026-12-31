# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 726 | 110 |
| LF 覆盖 | 1692 → 2328 | 259 → 351 |
| LF 新增 / 丢失覆盖 | 639 / 3 | 94 / 2 |
| 聚合输出 | 1685 → 2318 | 258 → 348 |
| 新增 / 丢失输出 | 640 / 7 | 93 / 3 |
| 预测变化样本 | 647 | 96 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 10 | 1 → 3 |
| 概率变化样本 | 647 | 96 |
| 最大概率差的均值 | 0.023107 | 0.024000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 15.95% |
| 全量 Macro-F1 | 20.05% | 26.78% |

验证集：修复 78 · 退化 0 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_citation_context | 9 | 3 |
| lf_sexist_profanity_female_insult | 210 | 31 |
| lf_sexist_essentialist_desire | 8 | 4 |
| lf_sexist_generic_female_generalization | 21 | 4 |
| lf_not_sexist_conversational_she | 478 | 69 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | be086e78bf9b6edc932b04a6d11bf0f4fcfbe17ffed50fe8162633f57ef5c374 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 6ee9bb2205cde457193f42f367a5dee64d887a36db83c1cc7bb39b9a6d09dc07 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 73d4e960397e816fc3e20e488b79366ee71df64b0da70ba063372cd3dd542561 |

</details>
