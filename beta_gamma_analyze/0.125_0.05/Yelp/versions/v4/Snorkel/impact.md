# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6205 | 759 |
| LF 覆盖 | 21431 → 22235 | 2746 → 2856 |
| LF 新增 / 丢失覆盖 | 1059 / 255 | 138 / 28 |
| 聚合输出 | 21431 → 22235 | 2746 → 2856 |
| 新增 / 丢失输出 | 1059 / 255 | 138 / 28 |
| 预测变化样本 | 2364 | 305 |
| 类别翻转 | 1050 | 139 |
| 投票未变但聚合预测变化 | 402 | 47 |
| LF 冲突 | 1842 → 2114 | 236 → 273 |
| 概率变化样本 | 20321 | 2625 |
| 最大概率差的均值 | 0.069344 | 0.073009 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.37% | 65.39% |
| 全量 Macro-F1 | 68.86% | 73.73% |

验证集：修复 218 · 退化 65 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_discourse | 969 | 113 |
| lf_neg_mixed_tail_balance | 3227 | 391 |
| lf_neg_wait_delay_pattern | 2187 | 296 |
| lf_neg_value_money_lexicon | 934 | 94 |
| lf_neg_staff_treatment_balance | 1066 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 16cc875599fdd8df42faab775a94cddec0c3a9df67bd298bbca0fb955a70b67f | 52cdaa322f50a19ca880a2f527565e22746b62d8b8d72effa39544fc7464121b |
| results/lf_votes.csv | 3e6536df65848ecee49a789f504e0d8ed9e253917222c87656ad17de3270f452 | ad12ecd7081a2809efd7356c34a8c87417ff66285168158bde5253a0701b5cf3 |
| Snorkel/weak_labels.csv | d5c7d27d8ac4231ed1c9f4aa6658c1a41ddf057db4d2ba3c51518dc32c9c3255 | f9dab5724d4b5c215642f4e8afa1f8abdf7f85adff0d80f97bfb5fbbb7c0882f |

</details>
