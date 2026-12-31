# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 737 | 116 |
| LF 覆盖 | 1692 → 2189 | 259 → 332 |
| LF 新增 / 丢失覆盖 | 510 / 13 | 76 / 3 |
| 聚合输出 | 1685 → 2170 | 258 → 329 |
| 新增 / 丢失输出 | 512 / 27 | 76 / 5 |
| 预测变化样本 | 539 | 82 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 20 | 1 → 3 |
| 概率变化样本 | 539 | 82 |
| 最大概率差的均值 | 0.019226 | 0.020750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 15.05% |
| 全量 Macro-F1 | 20.05% | 28.09% |

验证集：修复 62 · 退化 2 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_citation_context | 17 | 6 |
| lf_sexist_misogyny_lexicon_balance | 437 | 60 |
| lf_sexist_violent_wish | 87 | 21 |
| lf_not_sexist_lexicon_balance | 201 | 30 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 6ff40ed732b4fc6ef2f4446a70e2849fbd5139e758123ce42f9cec5c9878d2cf |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | ef8502826f02a05fb50f5556a2619dea93de1c2abb59bcbe8634df85923b57a0 |

</details>
