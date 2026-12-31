# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3746 | 472 |
| LF 覆盖 | 961 → 4010 | 77 → 487 |
| LF 新增 / 丢失覆盖 | 3072 / 23 | 413 / 3 |
| 聚合输出 | 953 → 3992 | 76 → 485 |
| 新增 / 丢失输出 | 3073 / 34 | 413 / 4 |
| 预测变化样本 | 3108 | 419 |
| 类别翻转 | 1 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 61 | 2 → 4 |
| 概率变化样本 | 3140 | 420 |
| 最大概率差的均值 | 0.137640 | 0.131242 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 30.02% |
| 全量 Macro-F1 | 18.97% | 60.82% |

验证集：修复 414 · 退化 4 · 新增误标 1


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
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | c8aa1c9af4b443ffb60a8446b44734ee43b4e6de211ee7ce8931233d3edb2ee2 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 78640f9d620c6e4750ee7a7b3b07174e97ed942385b8ab6f133fa483ce0389a1 |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | bde43e50669a38aa3259323004220c3774cf31f56c9becd6151398dae70b0646 |

</details>
