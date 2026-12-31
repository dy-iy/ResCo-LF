# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3519 | 495 |
| LF 覆盖 | 3353 → 5697 | 497 → 813 |
| LF 新增 / 丢失覆盖 | 2371 / 27 | 323 / 7 |
| 聚合输出 | 3353 → 5697 | 497 → 813 |
| 新增 / 丢失输出 | 2371 / 27 | 323 / 7 |
| 预测变化样本 | 2439 | 338 |
| 类别翻转 | 41 | 8 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 48 → 280 | 5 → 47 |
| 概率变化样本 | 5724 | 820 |
| 最大概率差的均值 | 0.127813 | 0.126227 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 38.27% |
| 全量 Macro-F1 | 35.66% | 51.60% |

验证集：修复 262 · 退化 3 · 新增误标 67


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 18 | 5 |
| lf_sports_play | 35 | 8 |
| lf_tech_platform_and_science | 2208 | 316 |
| lf_business_labor_market_lex | 709 | 96 |
| lf_world_geopolitical_events | 354 | 45 |
| lf_world_authority_unrest | 195 | 33 |
| lf_business_founder_profile | 207 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 2b896df9d25bfe8e59de0e21916c6de3b331aed3fbdd426887097e9bd695086b |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 36ba7225325c98246a94ef690eb92dac0d87e3c5e56be9836423544250fba749 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 7f2f79be823593875472ccb9db807e8335fcb527919940bded4c47a11bd9e649 |

</details>
