# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2062 | 244 |
| LF 覆盖 | 3311 → 4359 | 459 → 590 |
| LF 新增 / 丢失覆盖 | 1048 / 0 | 131 / 0 |
| 聚合输出 | 3311 → 4359 | 459 → 590 |
| 新增 / 丢失输出 | 1048 / 0 | 131 / 0 |
| 预测变化样本 | 1052 | 131 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 13 → 17 | 1 → 1 |
| 概率变化样本 | 3691 | 517 |
| 最大概率差的均值 | 0.002509 | 0.002125 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.59% | 35.64% |
| 全量 Macro-F1 | 43.39% | 48.08% |

验证集：修复 129 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 195f7923e6090982bb75442ec395e85bfa552796d8993a704da2dfa34addd77a | 3f8abb33e798197bf1896d2c3a76a16ecd30c2675818e7bb97809380eb78caa9 |
| results/lf_votes.csv | dac8b2f449a5b155790835962ecba770aa5d6c759b75c0f8b4689686e9ad06e3 | acf0dc5c3b2e8fd33e93c3215ae59141ca55fe9addb4fbbf7d8bc7ed810918c2 |
| Snorkel/weak_labels.csv | 513bcd0ad911d834f5d57284e5232b0e21831546deef6dd15ed82dd357bd7fb6 | 8cc3f82cb94a47eca14a95fd7b1d7a10c92dc3b176ba7d6817900f4e941898db |

</details>
