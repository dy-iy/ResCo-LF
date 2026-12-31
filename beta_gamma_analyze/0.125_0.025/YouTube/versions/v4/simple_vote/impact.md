# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 726 | 41 |
| LF 覆盖 | 1098 → 1343 | 99 → 108 |
| LF 新增 / 丢失覆盖 | 245 / 0 | 9 / 0 |
| 聚合输出 | 1078 → 1321 | 98 → 108 |
| 新增 / 丢失输出 | 245 / 2 | 10 / 0 |
| 预测变化样本 | 247 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 24 | 4 → 4 |
| 概率变化样本 | 247 | 10 |
| 最大概率差的均值 | 0.073053 | 0.039583 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.00% | 88.33% |
| 全量 Macro-F1 | 87.39% | 93.01% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_density_balance_spam | 559 | 38 |
| lf_url_domain_bare_spam | 239 | 8 |
| lf_subscribe_like_cta_spam | 80 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d41e20a006f8c1574182aa40617386f38489da59f3c89b57e6c97afc8e6d4aee | c9149652dbe809abe9f5e4f586b5d48c78470aab095be2b0229dd4467b24355e |
| results/lf_votes.csv | 0aad79da77a83c8821c0f2eb7a93e548f3e1e5a227a64a3dd185f717f446de52 | 7a69e2a1129add1af5f65d0416d4fd515499c79d90a2319cdefa44a3ff0bd4f5 |
| simple_vote/weak_labels.csv | c9b0dd6e672ee915d4bb0c8779620639420df20070f9bf3a7e354d536af88410 | c6ed07f628e1874fd753e80eb8dc48e85e91571d38ab269ae80319b305f6422c |

</details>
