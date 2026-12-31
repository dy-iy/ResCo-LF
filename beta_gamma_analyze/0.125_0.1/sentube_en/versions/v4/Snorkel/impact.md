# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1105 | 168 |
| LF 覆盖 | 5158 → 5665 | 785 → 860 |
| LF 新增 / 丢失覆盖 | 509 / 2 | 76 / 1 |
| 聚合输出 | 5158 → 5665 | 785 → 860 |
| 新增 / 丢失输出 | 509 / 2 | 76 / 1 |
| 预测变化样本 | 526 | 81 |
| 类别翻转 | 15 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 44 → 48 | 3 → 2 |
| 概率变化样本 | 4305 | 659 |
| 最大概率差的均值 | 0.002201 | 0.003554 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.88% | 52.56% |
| 全量 Macro-F1 | 54.26% | 63.19% |

验证集：修复 76 · 退化 1 · 新增误标 4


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
| Snorkel/metrics.json | 4516267881fe78cdd331cecfdc7152eb88994a1f0d8739071fde2863fd8ea204 | 9a51ce8d29c0323fd5b6dddd203fb2a800d4dcc8d1cc25baebb7e8cd7241d439 |
| results/lf_votes.csv | cee09a3557a5107d1982a5c9c8af6fd6ca7a9cff5dcf6ed41b21b6a03dbf0461 | dd3bbe064a2b4f277773bf6a5be0ddaaf5591d7cb2f4651e82363b43aecf77ab |
| Snorkel/weak_labels.csv | 4fc2ce454fe6181e4e6ab6c7ee785a74a73f5cf32b3ff5927b969becc50c64a6 | 4c86387db97736e4679d3d97e527bba386c1e16575992db36c28aeafa9b8832e |

</details>
