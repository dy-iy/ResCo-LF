# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8922 | 1201 |
| LF 覆盖 | 35474 → 38920 | 4147 → 4788 |
| LF 新增 / 丢失覆盖 | 4057 / 611 | 696 / 55 |
| 聚合输出 | 35474 → 38920 | 4147 → 4788 |
| 新增 / 丢失输出 | 4057 / 611 | 696 / 55 |
| 预测变化样本 | 5311 | 838 |
| 类别翻转 | 643 | 87 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 1505 → 1372 | 155 → 167 |
| 概率变化样本 | 39531 | 4843 |
| 最大概率差的均值 | 0.046234 | 0.049583 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 35.98% |
| 全量 Macro-F1 | 44.94% | 51.43% |

验证集：修复 704 · 退化 34 · 新增误标 78


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1166 | 121 |
| lf_tech_consumer_digital | 2812 | 439 |
| lf_sports_team_personnel | 980 | 183 |
| lf_business_finance_markets | 3613 | 344 |
| lf_business_retail_consumer | 677 | 171 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | 2b96561e1ad818bed95b14c794d814dce5da51502ca3816ecefac26520dc18f3 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | e7aa1cd411446e310d237e4047452e88f7067ba02beadbfde305ef7d2c0c8633 |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | fc60515805907d66e3673f6a204c3b8a9c2a0c5c678a4ed24f03c00c9e5e468e |

</details>
