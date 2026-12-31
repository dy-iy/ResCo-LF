# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 22051 | 2712 |
| LF 覆盖 | 35474 → 46017 | 4147 → 5693 |
| LF 新增 / 丢失覆盖 | 11504 / 961 | 1629 / 83 |
| 聚合输出 | 35474 → 46017 | 4147 → 5693 |
| 新增 / 丢失输出 | 11504 / 961 | 1629 / 83 |
| 预测变化样本 | 13838 | 1845 |
| 类别翻转 | 1373 | 133 |
| 投票未变但聚合预测变化 | 110 | 12 |
| LF 冲突 | 1505 → 2159 | 155 → 241 |
| 概率变化样本 | 46978 | 5776 |
| 最大概率差的均值 | 0.135540 | 0.140772 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 43.02% |
| 全量 Macro-F1 | 44.94% | 58.22% |

验证集：修复 1592 · 退化 77 · 新增误标 164


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 2858 | 321 |
| lf_sports_game_report | 6316 | 969 |
| lf_scitech_digital_products | 5320 | 647 |
| lf_business_finance_lexicon | 8771 | 863 |
| lf_business_retail_consumer | 781 | 194 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | 2466da948e2f83dbb91cba989352dd622c8b5bcbc363b805c5133f109903d31b |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 36b390c8fd3e6bd1871bc099dac7e8d9c0429c25619eee1076b055eb1d6d5796 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 0de5c84a1ce850c7e60feaab0ae0b0e4de847ca10f0e8401da08119e777d31ca |

</details>
