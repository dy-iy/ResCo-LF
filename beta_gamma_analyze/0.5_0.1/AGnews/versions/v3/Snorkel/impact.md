# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14427 | 2020 |
| LF 覆盖 | 35474 → 44345 | 4147 → 5489 |
| LF 新增 / 丢失覆盖 | 8871 / 0 | 1342 / 0 |
| 聚合输出 | 35474 → 44345 | 4147 → 5489 |
| 新增 / 丢失输出 | 8871 / 0 | 1342 / 0 |
| 预测变化样本 | 9947 | 1458 |
| 类别翻转 | 1076 | 116 |
| 投票未变但聚合预测变化 | 477 | 47 |
| LF 冲突 | 1505 → 2282 | 155 → 240 |
| 概率变化样本 | 44345 | 5489 |
| 最大概率差的均值 | 0.102044 | 0.111600 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 40.57% |
| 全量 Macro-F1 | 44.94% | 55.33% |

验证集：修复 1269 · 退化 48 · 新增误标 186


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_result | 5611 | 883 |
| lf_tech_consumer_electronics | 6118 | 725 |
| lf_biz_retail_shopping | 1124 | 187 |
| lf_sports_score_pattern | 2335 | 453 |
| lf_biz_bankruptcy_distress | 860 | 118 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | b9ed5ee028868a794823e3641597e70cc899afed193b31731610d12ba3773aac |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 8cdb409edc4d747909f17618c4516e382461254539c9f2863e9356f2428037d1 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 82bb27bd91796daf1e36fdf67c0ed4916c435d5f1a5a61ec588e499db9fe5b26 |

</details>
