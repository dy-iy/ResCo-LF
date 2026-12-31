# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1683 | 239 |
| LF 覆盖 | 5140 → 5716 | 749 → 826 |
| LF 新增 / 丢失覆盖 | 581 / 5 | 78 / 1 |
| 聚合输出 | 5140 → 5716 | 749 → 826 |
| 新增 / 丢失输出 | 581 / 5 | 78 / 1 |
| 预测变化样本 | 655 | 91 |
| 类别翻转 | 69 | 12 |
| 投票未变但聚合预测变化 | 4 | 3 |
| LF 冲突 | 189 → 245 | 34 → 39 |
| 概率变化样本 | 5721 | 827 |
| 最大概率差的均值 | 0.077016 | 0.074548 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.18% | 40.10% |
| 全量 Macro-F1 | 50.43% | 54.39% |

验证集：修复 77 · 退化 4 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_authority_pattern | 18 | 5 |
| lf_business_money_market_lex | 989 | 144 |
| lf_world_geo_governance_lex | 217 | 34 |
| lf_sci_study_discovery_lex | 293 | 40 |
| lf_business_career_selfhelp_lex | 254 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 399360b8ca05a5c30a432abeb8b537043ab202d03fcf828577419e257ee5bac6 | b6f4edcc0d9b366571d9bb07d99a6d115e0329889c437c154cf2ade4849ed8f1 |
| results/lf_votes.csv | be26fc6b0704e57f8f57a3371267cc48cf6188466f156583ccbc8e14038ccc50 | 8b31fad6f2c7feee179e4e113c18c1e0907916cf478c67952e7676ffb69cf9ef |
| Snorkel/weak_labels.csv | e427ff8132c07b4b758e33efd91ca99ad084ac7fbf53f2d7d2636c17b0b9713e | cfc12d2fcd8240f33293e24ce7198be3ea5ba034d50371f091d9d5ac2f420c53 |

</details>
