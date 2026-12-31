# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7288 | 1133 |
| LF 覆盖 | 35474 → 40069 | 4147 → 4978 |
| LF 新增 / 丢失覆盖 | 4595 / 0 | 831 / 0 |
| 聚合输出 | 34261 → 38526 | 4013 → 4812 |
| 新增 / 丢失输出 | 4614 / 349 | 834 / 35 |
| 预测变化样本 | 4969 | 869 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 1978 | 155 → 203 |
| 概率变化样本 | 5156 | 886 |
| 最大概率差的均值 | 0.037842 | 0.053606 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 35.75% |
| 全量 Macro-F1 | 44.33% | 50.97% |

验证集：修复 731 · 退化 14 · 新增误标 103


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
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | 11f02aaa626eff2da4caaae5d17ad957278d059318707f17e033052d1890c793 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 1dbd509a918d6ba2f2a4cd33089d09313e864f0fc533d296b389c11cd802c31a |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | cd3f0d8f63897e9d664797947a9530bc1e4c17ab984778a4b9bad5e9cdfa94fb |

</details>
