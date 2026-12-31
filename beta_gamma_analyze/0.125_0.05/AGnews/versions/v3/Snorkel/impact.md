# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 21703 | 2753 |
| LF 覆盖 | 35474 → 47679 | 4147 → 5885 |
| LF 新增 / 丢失覆盖 | 12205 / 0 | 1738 / 0 |
| 聚合输出 | 35474 → 47679 | 4147 → 5885 |
| 新增 / 丢失输出 | 12205 / 0 | 1738 / 0 |
| 预测变化样本 | 13024 | 1835 |
| 类别翻转 | 819 | 97 |
| 投票未变但聚合预测变化 | 115 | 14 |
| LF 冲突 | 1505 → 2523 | 155 → 284 |
| 概率变化样本 | 47679 | 5885 |
| 最大概率差的均值 | 0.143209 | 0.148146 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 43.77% |
| 全量 Macro-F1 | 44.94% | 58.23% |

验证集：修复 1643 · 退化 37 · 新增误标 187


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_scoring_narrative | 9203 | 1411 |
| lf_tech_digital_hardware | 4880 | 595 |
| lf_business_retail_consumer | 4366 | 423 |
| lf_world_disaster_casualty | 2356 | 228 |
| lf_business_market_debt | 2516 | 248 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | 4d51d290ddac20b9d14f696335dce267aeca293e04d31a4f97b957e3987ae757 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | fd501f6702c1c70880542cdde2631372209f25cfcf6590a302c4ac2ee0d49cd9 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 583293beb2350c302975a127a11d399e70cdb4e1dce03dcb440cbe8227730348 |

</details>
