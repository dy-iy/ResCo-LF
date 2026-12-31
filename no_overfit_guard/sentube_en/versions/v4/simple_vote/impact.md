# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1835 | 256 |
| LF 覆盖 | 3913 → 4504 | 555 → 641 |
| LF 新增 / 丢失覆盖 | 591 / 0 | 86 / 0 |
| 聚合输出 | 3894 → 4472 | 554 → 640 |
| 新增 / 丢失输出 | 597 / 19 | 86 / 0 |
| 预测变化样本 | 616 | 86 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 59 → 82 | 4 → 5 |
| 概率变化样本 | 653 | 89 |
| 最大概率差的均值 | 0.027261 | 0.027122 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.46% | 39.64% |
| 全量 Macro-F1 | 65.23% | 70.76% |

验证集：修复 83 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_shortlink_bait | 176 | 15 |
| lf_website_purchase_solicit | 34 | 7 |
| lf_no_promo_topic_talk | 1045 | 156 |
| lf_disagreement_correction | 313 | 56 |
| lf_evaluative_contrast_balance | 626 | 71 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 222e8172e57b89703f30d90f268b6dfd183a465909d932c3ebf2a404d148974c | 91595e34b194d3206c4bc6e7c170ab7ea408d9ea736b5665886323ae82b7e5c7 |
| results/lf_votes.csv | ec7aba550d1e3c146e1d5dae204ba306afa65b593b3f201e663eed25d0b72293 | daaf80c0af9799f7ef3712802792cd706c48c1640aa263ca29a6e2104a2b32a5 |
| simple_vote/weak_labels.csv | e9338f091ff4c223162fcb6fe04115cd77e549873d984ba961a7d98028a5b05b | 555971d10816da94bd2cf60485f62a14d3d71a666d9b2d8a081bfeca95440c6c |

</details>
