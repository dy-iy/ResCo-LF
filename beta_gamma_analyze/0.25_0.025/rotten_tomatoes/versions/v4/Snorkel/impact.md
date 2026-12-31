# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1364 | 163 |
| LF 覆盖 | 3059 → 3439 | 374 → 424 |
| LF 新增 / 丢失覆盖 | 451 / 71 | 58 / 8 |
| 聚合输出 | 3059 → 3439 | 374 → 424 |
| 新增 / 丢失输出 | 451 / 71 | 58 / 8 |
| 预测变化样本 | 571 | 72 |
| 类别翻转 | 49 | 6 |
| 投票未变但聚合预测变化 | 7 | 0 |
| LF 冲突 | 91 → 107 | 16 → 16 |
| 概率变化样本 | 3145 | 394 |
| 最大概率差的均值 | 0.037673 | 0.037647 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.64% | 33.62% |
| 全量 Macro-F1 | 41.51% | 47.64% |

验证集：修复 59 · 退化 6 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 172 | 22 |
| lf_neg_short_verdict_dismissal | 620 | 69 |
| lf_pos_attributive_quality | 233 | 38 |
| lf_neg_negation_critique | 126 | 16 |
| lf_pos_lexbalance_affect | 324 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bf7dd09db11ce71f53db83077fc7f41b2bd47148b64d4bb36cdd701d3b759df7 | d607105c9bb1de18dae5128df8feb65f027d28a6ef186310a35824656ff0146f |
| results/lf_votes.csv | 9db6e17d0908e3fccca9d60bb3aa759c6b2441f57c46b16e31d26f66ad38c454 | 9a50e09afbc596cf4acb8dd52eb34679d98518bf6b476658119da10fe086a263 |
| Snorkel/weak_labels.csv | ee6c432f9999d5d7b87ad416727bc494379300416a47373aee92590efff431d2 | 08bdc7aacf624c6265fc346dbee4bfa9a9b1f29a23143cb7c3d915b3d57b8af4 |

</details>
