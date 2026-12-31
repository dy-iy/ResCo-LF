# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 470 | 76 |
| LF 覆盖 | 1692 → 1978 | 259 → 289 |
| LF 新增 / 丢失覆盖 | 332 / 46 | 46 / 16 |
| 聚合输出 | 1685 → 1965 | 258 → 288 |
| 新增 / 丢失输出 | 336 / 56 | 46 / 16 |
| 预测变化样本 | 393 | 62 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 14 | 1 → 1 |
| 概率变化样本 | 393 | 62 |
| 最大概率差的均值 | 0.014048 | 0.015500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 13.45% |
| 全量 Macro-F1 | 20.05% | 23.12% |

验证集：修复 37 · 退化 9 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 46 | 15 |
| lf_not_sexist_citation_context | 9 | 4 |
| lf_sexist_generalized_negative_predicate | 174 | 27 |
| lf_not_sexist_advice_reply | 238 | 28 |
| lf_sexist_stereotype_generalization | 15 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 263a0dab6d9bab9b5deffca4fceeb4f3aeef40e1454bee2cefa5c51c0e162dfa |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 48f5807387b384e4d005ca13debc9f036ddf1e53795d4d7d49d6a1e4426cdaab |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 07275e24d2a40e64ad1c3f90552a4fbd74279f1a369b2f78c02c7ed5c3a754a6 |

</details>
