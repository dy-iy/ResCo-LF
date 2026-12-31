# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2166 | 235 |
| LF 覆盖 | 2596 → 3177 | 300 → 358 |
| LF 新增 / 丢失覆盖 | 581 / 0 | 58 / 0 |
| 聚合输出 | 2596 → 3177 | 300 → 358 |
| 新增 / 丢失输出 | 581 / 0 | 58 / 0 |
| 预测变化样本 | 754 | 78 |
| 类别翻转 | 173 | 20 |
| 投票未变但聚合预测变化 | 23 | 0 |
| LF 冲突 | 15 → 34 | 2 → 5 |
| 概率变化样本 | 2278 | 250 |
| 最大概率差的均值 | 0.041286 | 0.042317 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.60% | 68.40% |
| 全量 Macro-F1 | 65.34% | 82.36% |

验证集：修复 76 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_address_no_promo_ham | 1115 | 114 |
| lf_casual_contraction_no_promo_ham | 846 | 86 |
| lf_ring_call_now_spam | 264 | 31 |
| lf_casual_lex_balance_ham | 1058 | 115 |
| lf_high_pressure_digit_promo_spam | 173 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e30c8f2bfb8e70e4c00b53cd7ce571bc6bc92e8978ed1d00be6cb9178b172b38 | 663c6e520e2c3101c7ab2d942d6d2f273b00ca0230de92197a31c6925a872b4a |
| results/lf_votes.csv | d78a22607fec78e95e5cc52c1bbcb3d738ab1ffe48e95acb69caa1fc604b7fc5 | 7b0adbfdabd931362201ff5e2fab4a52aa1ed733b3657a245b231e63a8b4112c |
| Snorkel/weak_labels.csv | 61d0600f310b029989c3af6b0ccf3b116bdd311b2b393d1a3693a0bcad3886ef | 1f9602339377ff284e7fbfdd05631e902f2592a361a3ce6278a6b80d28c22501 |

</details>
