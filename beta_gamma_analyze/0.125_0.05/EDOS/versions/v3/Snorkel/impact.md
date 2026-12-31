# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 726 | 110 |
| LF 覆盖 | 1692 → 2328 | 259 → 351 |
| LF 新增 / 丢失覆盖 | 639 / 3 | 94 / 2 |
| 聚合输出 | 1692 → 2328 | 259 → 351 |
| 新增 / 丢失输出 | 639 / 3 | 94 / 2 |
| 预测变化样本 | 684 | 106 |
| 类别翻转 | 42 | 10 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 10 | 1 → 3 |
| 概率变化样本 | 2236 | 336 |
| 最大概率差的均值 | 0.008500 | 0.009117 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 13.15% |
| 全量 Macro-F1 | 12.05% | 16.40% |

验证集：修复 63 · 退化 0 · 新增误标 41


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
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 56b82ed69ffe54d74461fb6022730d25b5fc23ddc0e712ee6da2c030899c9e48 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 6ee9bb2205cde457193f42f367a5dee64d887a36db83c1cc7bb39b9a6d09dc07 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | f58fabcca7b99e362a1a256d464699a8a95af41351d29a74da378b5c4a7bb15d |

</details>
