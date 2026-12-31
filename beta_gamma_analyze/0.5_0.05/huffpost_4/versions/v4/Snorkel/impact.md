# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1086 | 171 |
| LF 覆盖 | 5668 → 6036 | 833 → 869 |
| LF 新增 / 丢失覆盖 | 420 / 52 | 44 / 8 |
| 聚合输出 | 5668 → 6036 | 833 → 869 |
| 新增 / 丢失输出 | 420 / 52 | 44 / 8 |
| 预测变化样本 | 539 | 61 |
| 类别翻转 | 67 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 249 → 330 | 31 → 55 |
| 概率变化样本 | 6056 | 870 |
| 最大概率差的均值 | 0.032958 | 0.031462 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.61% | 41.38% |
| 全量 Macro-F1 | 53.72% | 55.53% |

验证集：修复 40 · 退化 7 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_research_lex | 123 | 21 |
| lf_scitech_internet_media | 471 | 82 |
| lf_business_jobs_pay | 424 | 60 |
| lf_world_intl_orgs | 44 | 7 |
| lf_world_officials_safety | 62 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0bdca66b578ae6adf6bd9eb2aa457191e860bfd899250c3c8488f8e0e6ea827e | 0f2cc0550a7beb3799b00d26d33a5e6e95426e5e5e38b3fc6cfd5fbd5c7d7359 |
| results/lf_votes.csv | 6dc6e7aecdc4007b0188cd51f02d062bf38e008854381aacffe613e750bf20ec | eaef8db0c0c00ac845f6cf905bd7d51c5097532ef78983e1f42fbfa40e91acab |
| Snorkel/weak_labels.csv | 1b6147ed80822247446056e44aeb5d04c76d7c3bb8f8a9448459799d66473105 | fb1d2a9b56544f34d8189bd49ee7a7c7075759b0a3e70ad7bcff8a77cbe1aac5 |

</details>
