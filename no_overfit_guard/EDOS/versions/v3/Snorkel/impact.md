# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 121 | 24 |
| LF 覆盖 | 2024 → 2114 | 299 → 312 |
| LF 新增 / 丢失覆盖 | 93 / 3 | 16 / 3 |
| 聚合输出 | 2024 → 2114 | 299 → 312 |
| 新增 / 丢失输出 | 93 / 3 | 16 / 3 |
| 预测变化样本 | 112 | 19 |
| 类别翻转 | 16 | 0 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 7 → 4 | 0 → 0 |
| 概率变化样本 | 2115 | 315 |
| 最大概率差的均值 | 0.002024 | 0.002261 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.75% | 13.40% |
| 全量 Macro-F1 | 15.15% | 16.07% |

验证集：修复 13 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 7 | 3 |
| lf_new_neutral_discourse_0 | 89 | 14 |
| lf_new_dehumanize_objectify_1 | 22 | 5 |
| lf_new_gendered_target_insult_1 | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a24f293f84f24730e24588f71f995f18e89d8fb52b3cfe7563771840a0285e63 | 37e0d630338887fb8a1d99d7e6d75a4929733aadfcbff5292bae9f116ce02c7d |
| results/lf_votes.csv | 746ac328926aa8bc121ed142332822ef9b123318ed4991e14969cb50b0d001a9 | b6d29f7a2425ae70277b92b4e0e64e7cac99da1a43b058283027d092549049e4 |
| Snorkel/weak_labels.csv | 1076863c9775d62674b1ace95489a33077ca81773ea2571c8ee620e58018c8da | b225431a41b47ef65605ca96bb4f4d2a4c3241b1e4012ce1fac189bf62de9855 |

</details>
