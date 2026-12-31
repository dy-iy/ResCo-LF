# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2327 | 333 |
| LF 覆盖 | 3353 → 4927 | 497 → 714 |
| LF 新增 / 丢失覆盖 | 1574 / 0 | 217 / 0 |
| 聚合输出 | 3353 → 4927 | 497 → 714 |
| 新增 / 丢失输出 | 1574 / 0 | 217 / 0 |
| 预测变化样本 | 1644 | 226 |
| 类别翻转 | 70 | 9 |
| 投票未变但聚合预测变化 | 16 | 1 |
| LF 冲突 | 48 → 151 | 5 → 21 |
| 概率变化样本 | 4927 | 714 |
| 最大概率差的均值 | 0.108467 | 0.110070 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 34.73% |
| 全量 Macro-F1 | 35.66% | 49.85% |

验证集：修复 198 · 退化 5 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geo_conflict_lex | 731 | 114 |
| lf_business_workplace_lex | 806 | 115 |
| lf_scitech_discovery_lex | 601 | 86 |
| lf_business_founder_pattern | 233 | 32 |
| lf_world_authority_pattern | 360 | 62 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 9a32336c271767c75b78c2e830bd03114a7c03f8cde4cf21a30f9c5ea903fc24 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 2b3936270619ede20e324d9abae495e046121bb8fcdfa96e1420d9072d91b9da |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | c8909b0d0a07dfb38901d5d2ef6c73f276ac632876a4f71ea581ac45b24c1b01 |

</details>
