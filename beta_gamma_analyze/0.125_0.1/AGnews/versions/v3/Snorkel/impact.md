# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7288 | 1133 |
| LF 覆盖 | 35474 → 40069 | 4147 → 4978 |
| LF 新增 / 丢失覆盖 | 4595 / 0 | 831 / 0 |
| 聚合输出 | 35474 → 40069 | 4147 → 4978 |
| 新增 / 丢失输出 | 4595 / 0 | 831 / 0 |
| 预测变化样本 | 4934 | 866 |
| 类别翻转 | 339 | 35 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 1978 | 155 → 203 |
| 概率变化样本 | 40069 | 4978 |
| 最大概率差的均值 | 0.030470 | 0.037806 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 36.53% |
| 全量 Macro-F1 | 44.94% | 51.63% |

验证集：修复 750 · 退化 13 · 新增误标 115


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_scoring_recap | 2031 | 408 |
| lf_scitech_consumer_electronics | 2471 | 351 |
| lf_business_retail_holiday | 950 | 162 |
| lf_business_corporate_distress | 1003 | 114 |
| lf_business_deals_ma | 1047 | 119 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | 5a6f69bb6001c57b8431195b837a0b8f2b1d86adc65aee6072d349171110335b |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 1dbd509a918d6ba2f2a4cd33089d09313e864f0fc533d296b389c11cd802c31a |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | 48c5be7b822a4f6077e41feb5fa7b3f53ce2b1aa692f72cc19b2809907d0f680 |

</details>
