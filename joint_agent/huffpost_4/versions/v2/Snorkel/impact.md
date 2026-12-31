# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2737 | 375 |
| LF 覆盖 | 3353 → 5136 | 497 → 735 |
| LF 新增 / 丢失覆盖 | 1783 / 0 | 238 / 0 |
| 聚合输出 | 3353 → 5136 | 497 → 735 |
| 新增 / 丢失输出 | 1783 / 0 | 238 / 0 |
| 预测变化样本 | 1850 | 246 |
| 类别翻转 | 67 | 8 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 48 → 167 | 5 → 21 |
| 概率变化样本 | 5136 | 735 |
| 最大概率差的均值 | 0.134108 | 0.132222 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 36.18% |
| 全量 Macro-F1 | 35.66% | 50.81% |

验证集：修复 222 · 退化 2 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise_work | 1041 | 151 |
| lf_world_conflict_authority | 440 | 59 |
| lf_scitech_science_research | 882 | 114 |
| lf_world_leader_geopolitics | 273 | 42 |
| lf_business_finance_economy | 459 | 68 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | d0f62740bd889ab06e0bd4cc833041f6d5b5de78dc9da804d9473f274de5e3d1 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e70bf18fc5276915edce8b5fa9cb4fb437073ab15898e467b60f061e862b860b |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | a58dc23abdf32aa4dca8081b95bdf8c1e1af5ff2deee06ed8a42c0f7a9e0df14 |

</details>
