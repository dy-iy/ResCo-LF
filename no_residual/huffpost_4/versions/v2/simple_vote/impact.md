# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1594 | 236 |
| LF 覆盖 | 3353 → 4452 | 497 → 657 |
| LF 新增 / 丢失覆盖 | 1099 / 0 | 160 / 0 |
| 聚合输出 | 3308 → 4329 | 492 → 636 |
| 新增 / 丢失输出 | 1074 / 53 | 156 / 12 |
| 预测变化样本 | 1128 | 168 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 151 | 5 → 25 |
| 概率变化样本 | 1180 | 176 |
| 最大概率差的均值 | 0.064521 | 0.066917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 30.38% |
| 全量 Macro-F1 | 35.52% | 43.23% |

验证集：修复 122 · 退化 7 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_market_consumer | 876 | 130 |
| lf_tech_internet_platform | 391 | 60 |
| lf_world_disaster | 49 | 11 |
| lf_world_geopolitics | 261 | 34 |
| lf_business_workplace | 77 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 0d8db09e524274b91f7f21f4c6e5f76b053d5c3ba64618d648e2c7d06c3e99d1 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e30455de2cbc7c450b1b68778f0fed14a1a9c8b9efaa235e97a78cdc735202b8 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 1fd20003b40e5186009294f480c939adeeb94de64c49d49809ea0a3cba623916 |

</details>
