# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 21703 | 2753 |
| LF 覆盖 | 35474 → 47679 | 4147 → 5885 |
| LF 新增 / 丢失覆盖 | 12205 / 0 | 1738 / 0 |
| 聚合输出 | 34261 → 46012 | 4013 → 5675 |
| 新增 / 丢失输出 | 12443 / 692 | 1747 / 85 |
| 预测变化样本 | 13154 | 1833 |
| 类别翻转 | 19 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 2523 | 155 → 284 |
| 概率变化样本 | 13596 | 1889 |
| 最大概率差的均值 | 0.100059 | 0.112630 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 42.77% |
| 全量 Macro-F1 | 44.33% | 57.42% |

验证集：修复 1601 · 退化 42 · 新增误标 147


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
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | 9f1a240ba798247bb7af840521910794aee6284fbfacddf57915822c5e23afc7 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | fd501f6702c1c70880542cdde2631372209f25cfcf6590a302c4ac2ee0d49cd9 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | 4bdc06d140b102f3d123b67c5dbb7d39a36b162e890750799943fb25776d648f |

</details>
