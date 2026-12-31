# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1187 | 121 |
| LF 覆盖 | 2061 → 2596 | 249 → 300 |
| LF 新增 / 丢失覆盖 | 535 / 0 | 51 / 0 |
| 聚合输出 | 2061 → 2596 | 249 → 300 |
| 新增 / 丢失输出 | 535 / 0 | 51 / 0 |
| 预测变化样本 | 579 | 55 |
| 类别翻转 | 44 | 4 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 15 → 15 | 1 → 2 |
| 概率变化样本 | 1605 | 174 |
| 最大概率差的均值 | 0.024769 | 0.024292 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.20% | 53.60% |
| 全量 Macro-F1 | 55.33% | 65.34% |

验证集：修复 53 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_bulk_billing_spam | 58 | 9 |
| lf_discourse_slang_ham | 602 | 72 |
| lf_personal_question_ham | 360 | 26 |
| lf_url_commercial_spam | 101 | 7 |
| lf_laughter_interject_ham | 170 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 32050cfa0fc31a08dab3e845500b6b10573433cf0b841168243e3b70840f21ea | e30c8f2bfb8e70e4c00b53cd7ce571bc6bc92e8978ed1d00be6cb9178b172b38 |
| results/lf_votes.csv | 001fbbb14e8b2b703eddda8f08d5f0d904d9e4b5d71403b50fbc9ab7993331bb | d78a22607fec78e95e5cc52c1bbcb3d738ab1ffe48e95acb69caa1fc604b7fc5 |
| Snorkel/weak_labels.csv | 9095683a538b5012a2f817719cf8ad521ff72a6a272402c1ef9a42dfed1548e9 | 61d0600f310b029989c3af6b0ccf3b116bdd311b2b393d1a3693a0bcad3886ef |

</details>
