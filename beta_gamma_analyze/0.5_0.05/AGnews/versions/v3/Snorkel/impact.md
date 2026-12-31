# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 11415 | 1560 |
| LF 覆盖 | 35474 → 42254 | 4147 → 5180 |
| LF 新增 / 丢失覆盖 | 6780 / 0 | 1033 / 0 |
| 聚合输出 | 35474 → 42254 | 4147 → 5180 |
| 新增 / 丢失输出 | 6780 / 0 | 1033 / 0 |
| 预测变化样本 | 7833 | 1144 |
| 类别翻转 | 1053 | 111 |
| 投票未变但聚合预测变化 | 392 | 44 |
| LF 冲突 | 1505 → 2242 | 155 → 246 |
| 概率变化样本 | 42254 | 5180 |
| 最大概率差的均值 | 0.059870 | 0.063052 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 38.17% |
| 全量 Macro-F1 | 44.94% | 53.34% |

验证集：修复 979 · 退化 46 · 新增误标 160


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_gadgets_formats | 5134 | 640 |
| lf_sports_personnel | 2890 | 446 |
| lf_business_retail_consumer | 1494 | 273 |
| lf_business_deal_capital | 1846 | 203 |
| lf_business_market_move | 386 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | 32c2b6d98ee213af7d589d2d41718d85cbc72c863e6dff4043d74f26ea56aeba |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | ee73fdf57b031b2b60d3fb51d16222fb98e90c1fbbffe92a904bf86196bc5d89 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 177524f4b90d498d94c63f316135be34a8e8c44e10f6d384473f66c35f976e62 |

</details>
