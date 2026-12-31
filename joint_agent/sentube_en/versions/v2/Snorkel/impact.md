# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3746 | 472 |
| LF 覆盖 | 961 → 4010 | 77 → 487 |
| LF 新增 / 丢失覆盖 | 3072 / 23 | 413 / 3 |
| 聚合输出 | 961 → 4010 | 77 → 487 |
| 新增 / 丢失输出 | 3072 / 23 | 413 / 3 |
| 预测变化样本 | 3118 | 416 |
| 类别翻转 | 23 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 61 | 2 → 4 |
| 概率变化样本 | 4025 | 489 |
| 最大概率差的均值 | 0.010052 | 0.008393 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 29.03% |
| 全量 Macro-F1 | 12.65% | 31.06% |

验证集：修复 398 · 退化 3 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 85 | 11 |
| lf_gift_voucher_offer | 22 | 9 |
| lf_shortlink_bait | 31 | 5 |
| lf_casual_opinion | 3574 | 448 |
| lf_search_promo | 84 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | d7b10e43ada7c11d9d22e810ceedd086c0e6d0c8bf84ccf4139edc95303b372d |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 78640f9d620c6e4750ee7a7b3b07174e97ed942385b8ab6f133fa483ce0389a1 |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | 7b100bb5f9ee813aa989ed879126abb38df0a36e8cfdd8dbbe218b6a2608b374 |

</details>
