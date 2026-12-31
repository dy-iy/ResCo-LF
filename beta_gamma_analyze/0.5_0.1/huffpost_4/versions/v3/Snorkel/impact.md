# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2563 | 365 |
| LF 覆盖 | 3353 → 5140 | 497 → 749 |
| LF 新增 / 丢失覆盖 | 1787 / 0 | 252 / 0 |
| 聚合输出 | 3353 → 5140 | 497 → 749 |
| 新增 / 丢失输出 | 1787 / 0 | 252 / 0 |
| 预测变化样本 | 1838 | 258 |
| 类别翻转 | 51 | 6 |
| 投票未变但聚合预测变化 | 10 | 1 |
| LF 冲突 | 48 → 189 | 5 → 34 |
| 概率变化样本 | 5140 | 749 |
| 最大概率差的均值 | 0.104245 | 0.104345 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 36.18% |
| 全量 Macro-F1 | 35.66% | 50.43% |

验证集：修复 223 · 退化 3 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_lex | 1008 | 147 |
| lf_business_workforce_lex | 956 | 142 |
| lf_world_security_lex | 517 | 70 |
| lf_business_founder_pattern | 191 | 25 |
| lf_world_authority_pattern | 181 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 399360b8ca05a5c30a432abeb8b537043ab202d03fcf828577419e257ee5bac6 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | be26fc6b0704e57f8f57a3371267cc48cf6188466f156583ccbc8e14038ccc50 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | e427ff8132c07b4b758e33efd91ca99ad084ac7fbf53f2d7d2636c17b0b9713e |

</details>
