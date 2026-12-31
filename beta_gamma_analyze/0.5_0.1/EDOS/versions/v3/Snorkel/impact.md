# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 737 | 116 |
| LF 覆盖 | 1692 → 2189 | 259 → 332 |
| LF 新增 / 丢失覆盖 | 510 / 13 | 76 / 3 |
| 聚合输出 | 1692 → 2189 | 259 → 332 |
| 新增 / 丢失输出 | 510 / 13 | 76 / 3 |
| 预测变化样本 | 591 | 93 |
| 类别翻转 | 68 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 20 | 1 → 3 |
| 概率变化样本 | 2202 | 335 |
| 最大概率差的均值 | 0.010648 | 0.011281 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 11.95% |
| 全量 Macro-F1 | 12.05% | 15.80% |

验证集：修复 39 · 退化 0 · 新增误标 51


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
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 5d53fb492e2084fa6f61467e13e7d2e3e1ffcfd61746605606579d9ed6c6a7f7 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | f7851de26b4cb7fd0b480667c12af211d036a96fcf072c4ce4e9e374598d6694 |

</details>
