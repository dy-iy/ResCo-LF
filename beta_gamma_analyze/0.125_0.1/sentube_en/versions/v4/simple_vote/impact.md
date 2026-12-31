# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1105 | 168 |
| LF 覆盖 | 5158 → 5665 | 785 → 860 |
| LF 新增 / 丢失覆盖 | 509 / 2 | 76 / 1 |
| 聚合输出 | 5150 → 5653 | 784 → 860 |
| 新增 / 丢失输出 | 510 / 7 | 77 / 1 |
| 预测变化样本 | 517 | 78 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 44 → 48 | 3 → 2 |
| 概率变化样本 | 517 | 78 |
| 最大概率差的均值 | 0.022842 | 0.024345 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.88% | 53.68% |
| 全量 Macro-F1 | 77.50% | 83.76% |

验证集：修复 77 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_price_listing_or_shortlink_query | 32 | 11 |
| lf_brand_topic_casual | 821 | 116 |
| lf_skeptical_disbelief_reaction | 103 | 25 |
| lf_purchase_advice_no_price | 180 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 64791c05665d76212d56b1b8a291f032ad5c6a8365fc6cf9e7ce1d0f19fe8609 | adda822c88955d69f6284aeb1b0505f2a6ce410864fdcf672ab34e87ba64d42d |
| results/lf_votes.csv | cee09a3557a5107d1982a5c9c8af6fd6ca7a9cff5dcf6ed41b21b6a03dbf0461 | dd3bbe064a2b4f277773bf6a5be0ddaaf5591d7cb2f4651e82363b43aecf77ab |
| simple_vote/weak_labels.csv | 3ded73ca23a1a4ca6b928f655272314c2ffb87765170e5ce7e9b5412404d9b95 | 92f0924614e940e66f3477d1e3e4ca71c2721e31d04d830f9eb8e2a5d40d68ab |

</details>
