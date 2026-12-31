# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1640 | 199 |
| LF 覆盖 | 4376 → 4979 | 631 → 720 |
| LF 新增 / 丢失覆盖 | 603 / 0 | 89 / 0 |
| 聚合输出 | 4370 → 4972 | 630 → 719 |
| 新增 / 丢失输出 | 606 / 4 | 89 / 0 |
| 预测变化样本 | 610 | 89 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 11 | 1 → 1 |
| 概率变化样本 | 610 | 89 |
| 最大概率差的均值 | 0.026870 | 0.027778 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.20% | 44.76% |
| 全量 Macro-F1 | 72.67% | 75.52% |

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
| simple_vote/metrics.json | b9efd9e007b07d7b1ccb9f01f6f3b0cbf84268199a4986186ec64763eb994326 | 32b1c626de9fa4188f072b67f2a9ee2dd45e277bc7af716ce5b3b3a17a350da2 |
| results/lf_votes.csv | 811ce49c8e3ef18903f5965dda5e65da307103166c237ce98df208ac80ddf2cb | bc3b5b31e91034f931a42114853df6a36f59d4460a2a7a17accc086d46aee7e4 |
| simple_vote/weak_labels.csv | f5969f4517db5e0d8982b7eb6154602a2ef0b5894d56de64bbc9b66b109d6f95 | b1f0afe310db659ab87a83adad9886bd818efc33105a39b98fabcea21030c6fe |

</details>
