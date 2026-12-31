# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2615 | 347 |
| LF 覆盖 | 3353 → 5073 | 497 → 727 |
| LF 新增 / 丢失覆盖 | 1720 / 0 | 230 / 0 |
| 聚合输出 | 3353 → 5073 | 497 → 727 |
| 新增 / 丢失输出 | 1720 / 0 | 230 / 0 |
| 预测变化样本 | 1773 | 236 |
| 类别翻转 | 53 | 6 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 48 → 195 | 5 → 20 |
| 概率变化样本 | 5073 | 727 |
| 最大概率差的均值 | 0.097222 | 0.095337 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 35.59% |
| 全量 Macro-F1 | 35.66% | 50.90% |

验证集：修复 210 · 退化 1 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geopol_lex | 749 | 104 |
| lf_scitech_science_tech_lex | 860 | 106 |
| lf_business_commerce_lex | 794 | 100 |
| lf_business_workforce_lex | 207 | 36 |
| lf_world_protest_rights | 114 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | cce607b283adc822c6d34ab415f889e7ac152497daeafb73603634a0f6d6d8b6 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e16cdad1480b3831c3f2de0dcad2ab6d606e39dda86c9cbb7211b6f34ce150bc |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | b8fdd3cd6b0361bd75d82e6fbb0f08777a8c220d2d4652ed31fc05aeef17a7ee |

</details>
