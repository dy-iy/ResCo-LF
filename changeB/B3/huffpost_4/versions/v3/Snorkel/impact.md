# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1481 | 197 |
| LF 覆盖 | 3353 → 4403 | 497 → 635 |
| LF 新增 / 丢失覆盖 | 1050 / 0 | 138 / 0 |
| 聚合输出 | 3353 → 4403 | 497 → 635 |
| 新增 / 丢失输出 | 1050 / 0 | 138 / 0 |
| 预测变化样本 | 1088 | 142 |
| 类别翻转 | 38 | 4 |
| 投票未变但聚合预测变化 | 7 | 1 |
| LF 冲突 | 48 → 110 | 5 → 14 |
| 概率变化样本 | 4403 | 635 |
| 最大概率差的均值 | 0.046542 | 0.044414 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 31.19% |
| 全量 Macro-F1 | 35.66% | 44.68% |

验证集：修复 128 · 退化 1 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise_lex | 631 | 83 |
| lf_tech_science_cluster | 522 | 68 |
| lf_world_geopol_broad | 340 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 004858c7376e6e2d73ff0bf325086204842a0c01aab0d1f18caeef47ea01fe24 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 7f185edea2b00b65f00f4ad3dbf6692e580214ad5f35b21ade41a4d4ea997967 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 6492d89e1bb19016691c3a82e1afe0843c70f85abf0289b778ace4be29955b4f |

</details>
