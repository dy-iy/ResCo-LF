# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1594 | 236 |
| LF 覆盖 | 3353 → 4452 | 497 → 657 |
| LF 新增 / 丢失覆盖 | 1099 / 0 | 160 / 0 |
| 聚合输出 | 3353 → 4452 | 497 → 657 |
| 新增 / 丢失输出 | 1099 / 0 | 160 / 0 |
| 预测变化样本 | 1148 | 170 |
| 类别翻转 | 49 | 10 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 48 → 151 | 5 → 25 |
| 概率变化样本 | 4452 | 657 |
| 最大概率差的均值 | 0.054587 | 0.056480 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 30.97% |
| 全量 Macro-F1 | 35.66% | 43.72% |

验证集：修复 128 · 退化 5 · 新增误标 41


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
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | e21671ccc781a3b5119f28ac75cfa8feb80119b47b444e28442de0f80f87f598 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e30455de2cbc7c450b1b68778f0fed14a1a9c8b9efaa235e97a78cdc735202b8 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 4278d8a455fc249d4e562cab23afdf045a1188a43e53b65a613644d965b8a908 |

</details>
