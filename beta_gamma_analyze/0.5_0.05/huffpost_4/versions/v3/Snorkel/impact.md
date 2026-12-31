# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3505 | 515 |
| LF 覆盖 | 3353 → 5668 | 497 → 833 |
| LF 新增 / 丢失覆盖 | 2315 / 0 | 339 / 3 |
| 聚合输出 | 3353 → 5668 | 497 → 833 |
| 新增 / 丢失输出 | 2315 / 0 | 339 / 3 |
| 预测变化样本 | 2391 | 349 |
| 类别翻转 | 76 | 7 |
| 投票未变但聚合预测变化 | 10 | 0 |
| LF 冲突 | 48 → 249 | 5 → 31 |
| 概率变化样本 | 5668 | 836 |
| 最大概率差的均值 | 0.150882 | 0.157014 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 39.61% |
| 全量 Macro-F1 | 35.66% | 53.72% |

验证集：修复 289 · 退化 5 · 新增误标 57


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 4 | 5 |
| lf_world_geopolitics_lex | 747 | 96 |
| lf_business_economy_lex | 1674 | 240 |
| lf_scitech_research_lex | 1136 | 182 |
| lf_business_workplace_lex | 86 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 0bdca66b578ae6adf6bd9eb2aa457191e860bfd899250c3c8488f8e0e6ea827e |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 6dc6e7aecdc4007b0188cd51f02d062bf38e008854381aacffe613e750bf20ec |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 1b6147ed80822247446056e44aeb5d04c76d7c3bb8f8a9448459799d66473105 |

</details>
