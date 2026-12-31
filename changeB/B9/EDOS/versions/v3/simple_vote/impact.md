# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 433 | 78 |
| LF 覆盖 | 1692 → 1925 | 259 → 296 |
| LF 新增 / 丢失覆盖 | 303 / 70 | 56 / 19 |
| 聚合输出 | 1685 → 1918 | 258 → 295 |
| 新增 / 丢失输出 | 307 / 74 | 56 / 19 |
| 预测变化样本 | 381 | 75 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 1 → 1 |
| 概率变化样本 | 382 | 75 |
| 最大概率差的均值 | 0.013631 | 0.018750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 13.90% |
| 全量 Macro-F1 | 20.05% | 23.19% |

验证集：修复 48 · 退化 11 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 55 | 17 |
| lf_not_sexist_citation_context | 31 | 7 |
| lf_sexist_desire_stereotype | 12 | 5 |
| lf_sexist_women_negative_claims | 52 | 9 |
| lf_not_sexist_advice_no_insult | 285 | 42 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 1e510541bdd8a282bc74fe3ecb94616afb2cce6b5d680898f0266dc7b3ded978 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | b0652b5d5d0d39f6b370436b5ce2b96b607c7dc9aea42f4d50ed7da421523267 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 9d3a621edd62ff4d099277edb67905d300a653fc1ae79659b557f4323d32e71b |

</details>
