# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20208 | 2552 |
| LF 覆盖 | 35474 → 46775 | 4147 → 5764 |
| LF 新增 / 丢失覆盖 | 11301 / 0 | 1617 / 0 |
| 聚合输出 | 35474 → 46775 | 4147 → 5764 |
| 新增 / 丢失输出 | 11301 / 0 | 1617 / 0 |
| 预测变化样本 | 12407 | 1727 |
| 类别翻转 | 1106 | 110 |
| 投票未变但聚合预测变化 | 408 | 46 |
| LF 冲突 | 1505 → 2620 | 155 → 252 |
| 概率变化样本 | 46775 | 5764 |
| 最大概率差的均值 | 0.123440 | 0.124246 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 42.83% |
| 全量 Macro-F1 | 44.94% | 57.68% |

验证集：修复 1535 · 退化 42 · 新增误标 190


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_game_recap | 3280 | 645 |
| lf_tech_product_internet | 8980 | 982 |
| lf_world_disaster_conflict | 4659 | 464 |
| lf_biz_retail_consumer | 1070 | 224 |
| lf_biz_finance_distress | 2806 | 274 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | fa45f0c703d0b73af72779275510340476c234c99f4ab479bfbb7ecec426fe81 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 37f12d0a1870a5d2d99640aac648a45ba9ca4ad21761ced46ca25e959af27599 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 79d61e69c706d71d64530d4750ccaa6efa2d6c129f04b656895ba662dc92c2a6 |

</details>
