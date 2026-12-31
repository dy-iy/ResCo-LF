# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1039 | 136 |
| LF 覆盖 | 5617 → 5761 | 811 → 839 |
| LF 新增 / 丢失覆盖 | 144 / 0 | 28 / 0 |
| 聚合输出 | 5617 → 5761 | 811 → 839 |
| 新增 / 丢失输出 | 144 / 0 | 28 / 0 |
| 预测变化样本 | 170 | 34 |
| 类别翻转 | 26 | 6 |
| 投票未变但聚合预测变化 | 4 | 1 |
| LF 冲突 | 49 → 56 | 2 → 2 |
| 概率变化样本 | 2390 | 373 |
| 最大概率差的均值 | 0.002002 | 0.003084 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.44% | 51.19% |
| 全量 Macro-F1 | 53.04% | 60.98% |

验证集：修复 29 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_price_listing_spam | 33 | 9 |
| lf_short_emphasis_reaction | 254 | 47 |
| lf_mixed_sentiment_comment | 755 | 80 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 17e7ae4fbfad749ba0942ac0d4f935b43e4143f75cb9b7de9f6298bed8aaa596 | b5a65f00e1dc33f047a3b1823706ed5c11231631b0e157b096ce6a2c7f533ad9 |
| results/lf_votes.csv | 5f3671655f236191c18f12b461c0b786dace659c8ad2d358efdd9df48ab8b43f | d97b28cb04798b2c3e3ec530fbe660935202cea412ea0039345ad65a3610e8a7 |
| Snorkel/weak_labels.csv | b0941ed88c877582e04a50236347adc154cae7c3dee8b73cdbb2c7e95bb0baa6 | 03c789cdbe265b7862f7af393b996e1b580e1308a2551514f2cb3b992419d88b |

</details>
