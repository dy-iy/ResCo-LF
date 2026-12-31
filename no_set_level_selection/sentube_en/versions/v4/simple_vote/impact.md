# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2062 | 244 |
| LF 覆盖 | 3311 → 4359 | 459 → 590 |
| LF 新增 / 丢失覆盖 | 1048 / 0 | 131 / 0 |
| 聚合输出 | 3299 → 4343 | 458 → 589 |
| 新增 / 丢失输出 | 1048 / 4 | 131 / 0 |
| 预测变化样本 | 1052 | 131 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 13 → 17 | 1 → 1 |
| 概率变化样本 | 1052 | 131 |
| 最大概率差的均值 | 0.046479 | 0.040886 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.53% | 36.64% |
| 全量 Macro-F1 | 64.46% | 70.20% |

验证集：修复 130 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_auto_opinion_non_spam | 1714 | 213 |
| lf_offer_join_money_spam | 8 | 3 |
| lf_video_comment_non_spam | 423 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 62f06cc0c0beb3ea667ed16297b7839ebf6e02eee9420f69fee4ff1a733cc0a0 | 0405df813b83f212b60cae678914f66188834f831afd0981d48613b373d5af2a |
| results/lf_votes.csv | dac8b2f449a5b155790835962ecba770aa5d6c759b75c0f8b4689686e9ad06e3 | acf0dc5c3b2e8fd33e93c3215ae59141ca55fe9addb4fbbf7d8bc7ed810918c2 |
| simple_vote/weak_labels.csv | f6a40029515c63b57b68b24bae992ec1dbcfe901dd541b9ffdaa276435129a79 | 754f08e17f95340471ea24025a655a4eae471a441a12132ca0bf8d073c194162 |

</details>
