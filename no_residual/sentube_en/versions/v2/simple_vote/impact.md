# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 7199 | 1096 |
| LF 覆盖 | 961 → 7390 | 77 → 1109 |
| LF 新增 / 丢失覆盖 | 6465 / 36 | 1041 / 9 |
| 聚合输出 | 953 → 7378 | 76 → 1108 |
| 新增 / 丢失输出 | 6464 / 39 | 1041 / 9 |
| 预测变化样本 | 6503 | 1052 |
| 类别翻转 | 0 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 47 | 2 → 3 |
| 概率变化样本 | 6532 | 1053 |
| 最大概率差的均值 | 0.287348 | 0.328808 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 69.04% |
| 全量 Macro-F1 | 18.97% | 84.99% |

验证集：修复 1043 · 退化 8 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 128 | 17 |
| lf_casual_short_no_promo | 6246 | 961 |
| lf_promo_cta_link | 199 | 19 |
| lf_promo_rewards_signup | 39 | 9 |
| lf_opinion_net_polarity | 1729 | 246 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | 652d32f233b4cb662322a2426dda890a5044e489026ef8ca00f5541d7423e957 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 6e77f42273d0fbb1aada99993aaa9168be48b5f3b14196edeaa0a54425a9c119 |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | 002ee44a487b03a431e1c10b3d4521c5a8d2418365e06fd44e15bdf671eb7c6c |

</details>
