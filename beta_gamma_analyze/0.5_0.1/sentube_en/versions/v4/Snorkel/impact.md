# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1640 | 199 |
| LF 覆盖 | 4376 → 4979 | 631 → 720 |
| LF 新增 / 丢失覆盖 | 603 / 0 | 89 / 0 |
| 聚合输出 | 4376 → 4979 | 631 → 720 |
| 新增 / 丢失输出 | 603 / 0 | 89 / 0 |
| 预测变化样本 | 603 | 89 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 11 | 1 → 1 |
| 概率变化样本 | 2272 | 338 |
| 最大概率差的均值 | 0.001276 | 0.001204 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.33% | 43.88% |
| 全量 Macro-F1 | 53.12% | 55.95% |

验证集：修复 89 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_meme_reaction | 329 | 50 |
| lf_device_sentiment_balance | 888 | 87 |
| lf_comparison_choice_stance | 259 | 32 |
| lf_hypothetical_reaction | 220 | 28 |
| lf_song_timestamp_query | 92 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e423f5a9c16019eb3de413a496a456d97d3a55859d34f9f405000680451d13f5 | b7dbacb6a6e341f9954c41a93292ab38f2571caba6fc572fef15ae94e747297d |
| results/lf_votes.csv | 811ce49c8e3ef18903f5965dda5e65da307103166c237ce98df208ac80ddf2cb | bc3b5b31e91034f931a42114853df6a36f59d4460a2a7a17accc086d46aee7e4 |
| Snorkel/weak_labels.csv | cbecc63a0586382fc0a888e19f1191f980fc694381e8704eca137cdb064f3e3b | 24c5ab4c7255ad902f165c51266a300f9b344ad7d5a0105e2afcc12b70868529 |

</details>
