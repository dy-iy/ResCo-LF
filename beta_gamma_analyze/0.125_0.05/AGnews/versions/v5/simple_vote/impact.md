# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5639 | 648 |
| LF 覆盖 | 52702 → 54082 | 6600 → 6787 |
| LF 新增 / 丢失覆盖 | 1380 / 0 | 187 / 0 |
| 聚合输出 | 51162 → 52528 | 6392 → 6582 |
| 新增 / 丢失输出 | 1562 / 196 | 212 / 22 |
| 预测变化样本 | 1758 | 234 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2576 → 2853 | 312 → 343 |
| 概率变化样本 | 2078 | 259 |
| 最大概率差的均值 | 0.012430 | 0.013224 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.63% | 49.92% |
| 全量 Macro-F1 | 62.70% | 63.76% |

验证集：修复 167 · 退化 13 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy_rights | 1480 | 244 |
| lf_tech_consumer_electronics | 1505 | 212 |
| lf_business_quarterly_results | 2388 | 165 |
| lf_business_mortgage_housing | 181 | 28 |
| lf_business_labor_employment | 172 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 505c2ea12083e5ab837dc92d2932023aadfdab87829600f86c54cb41e065716e | e9064dd9c4db7734b058c9f6799b38d50f935704a8ddf55c174d8bb74f95f0d2 |
| results/lf_votes.csv | 05768705873f01ecf3f094c14440e1db262383951dc0a1082347a788d73c2a00 | b5436783e8104138170468055fef4dbbd79040d85867abdcc7641c82a07c6c5e |
| simple_vote/weak_labels.csv | e8825c552cef7321bf94b874a4eebd303cc885e9ce62a155177ff3deefd87a24 | 5b6795312b8b79e15b46aeeb1ff05cb283fc3f22468414ca1fecb174f5f89b78 |

</details>
