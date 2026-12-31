# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3547 | 499 |
| LF 覆盖 | 11775 → 11789 | 1711 → 1715 |
| LF 新增 / 丢失覆盖 | 92 / 78 | 13 / 9 |
| 聚合输出 | 11775 → 11789 | 1711 → 1715 |
| 新增 / 丢失输出 | 92 / 78 | 13 / 9 |
| 预测变化样本 | 226 | 32 |
| 类别翻转 | 56 | 10 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1620 → 1876 | 222 → 267 |
| 概率变化样本 | 2334 | 346 |
| 最大概率差的均值 | 0.007600 | 0.007466 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 86.94% | 87.32% |
| 全量 Macro-F1 | 82.47% | 83.22% |

验证集：修复 16 · 退化 9 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 2620 | 350 |
| lf_neg_food_dining_lex | 80 | 9 |
| lf_neg_noise_comfort_lex | 667 | 98 |
| lf_neg_mixed_disappointment_markers | 117 | 16 |
| lf_neg_strict_verdict_global | 301 | 47 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 16ddc2cd90cff3b71a2f92fd3f620f6aba13c4952328f15715443ff9e2b9d9c4 | dd7350d6a323b02fb924fe74de4f1468515a21de8530ef1a6f22dffc59d3ec82 |
| results/lf_votes.csv | aa33f89e9c25ed56bef98b6b3b565caa456764a2e6af546066cb006950c2b459 | 376f3295e340aeed975db0288cb2531355426da6f23b6a69ab8f768a5ee75453 |
| Snorkel/weak_labels.csv | 85e7ab13282be206fffd3defaa9cbf09a3575ab2af1369899fbe7d79539b83c3 | 3c43118f8d423271f48af1abf3cd63ed72d08626b6974111e19c15c9eb1f3505 |

</details>
