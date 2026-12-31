# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1187 | 142 |
| LF 覆盖 | 3439 → 3727 | 424 → 460 |
| LF 新增 / 丢失覆盖 | 288 / 0 | 36 / 0 |
| 聚合输出 | 3439 → 3727 | 424 → 460 |
| 新增 / 丢失输出 | 288 / 0 | 36 / 0 |
| 预测变化样本 | 327 | 42 |
| 类别翻转 | 39 | 6 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 107 → 169 | 16 → 27 |
| 概率变化样本 | 3036 | 390 |
| 最大概率差的均值 | 0.024855 | 0.027805 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.62% | 36.34% |
| 全量 Macro-F1 | 47.64% | 50.09% |

验证集：修复 33 · 退化 4 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexbalance_hedged | 669 | 85 |
| lf_neg_draggy_or_copout | 81 | 12 |
| lf_neg_ironic_dismissal | 123 | 16 |
| lf_pos_affirmative_praise | 106 | 15 |
| lf_neg_lexbalance_v2 | 272 | 30 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d607105c9bb1de18dae5128df8feb65f027d28a6ef186310a35824656ff0146f | 775a8d0aa429e07944b2e4bfdd9522c0e804566a805bc9fc2ebaa5430f9ecf77 |
| results/lf_votes.csv | 9a50e09afbc596cf4acb8dd52eb34679d98518bf6b476658119da10fe086a263 | f79d2ffade9dce8dffb46af8d56e03da223f478bb6cf55b609f41f4ba982b3b1 |
| Snorkel/weak_labels.csv | 08bdc7aacf624c6265fc346dbee4bfa9a9b1f29a23143cb7c3d915b3d57b8af4 | 176fac93204090c63a5775fd10fecfc621dedb5c6b2f4ca8bccd0ce3763bd318 |

</details>
