# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3547 | 499 |
| LF 覆盖 | 11775 → 11789 | 1711 → 1715 |
| LF 新增 / 丢失覆盖 | 92 / 78 | 13 / 9 |
| 聚合输出 | 11314 → 11232 | 1656 → 1643 |
| 新增 / 丢失输出 | 210 / 292 | 30 / 43 |
| 预测变化样本 | 526 | 75 |
| 类别翻转 | 24 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1620 → 1876 | 222 → 267 |
| 概率变化样本 | 1075 | 155 |
| 最大概率差的均值 | 0.024157 | 0.022685 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 85.30% | 83.99% |
| 全量 Macro-F1 | 83.64% | 83.37% |

验证集：修复 14 · 退化 38 · 新增误标 18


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
| simple_vote/metrics.json | 0be4f57088a41e2e84b6ba29240d7c37462b6a360600c601fef2d835c88a4edc | 836ef9be3f826b06bc968f34e7c6048fbf41285c2740e8894a83681a791c2703 |
| results/lf_votes.csv | aa33f89e9c25ed56bef98b6b3b565caa456764a2e6af546066cb006950c2b459 | 376f3295e340aeed975db0288cb2531355426da6f23b6a69ab8f768a5ee75453 |
| simple_vote/weak_labels.csv | 45d1c779fe62dcc681bd2799f391a4f52fbb3bd259162c371c8f92f7f22861ca | 95e91937b5b17a9bf01121d2c261d8ef29060089036f3cb181f9ac7ea563230e |

</details>
