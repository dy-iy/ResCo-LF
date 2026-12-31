# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2327 | 333 |
| LF 覆盖 | 3353 → 4927 | 497 → 714 |
| LF 新增 / 丢失覆盖 | 1574 / 0 | 217 / 0 |
| 聚合输出 | 3308 → 4815 | 492 → 701 |
| 新增 / 丢失输出 | 1575 / 68 | 219 / 10 |
| 预测变化样本 | 1652 | 231 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 151 | 5 → 21 |
| 概率变化样本 | 1678 | 235 |
| 最大概率差的均值 | 0.093772 | 0.091743 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 34.35% |
| 全量 Macro-F1 | 35.52% | 49.63% |

验证集：修复 195 · 退化 6 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geo_conflict_lex | 731 | 114 |
| lf_business_workplace_lex | 806 | 115 |
| lf_scitech_discovery_lex | 601 | 86 |
| lf_business_founder_pattern | 233 | 32 |
| lf_world_authority_pattern | 360 | 62 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | ad473cdba744d7a4ec7cd318e8ee80a1c38dfccb998c754b4dd6cd8fb5eec269 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 2b3936270619ede20e324d9abae495e046121bb8fcdfa96e1420d9072d91b9da |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | d423b4d3445dcf0c4bd0c03825dae73396bb2661d8b3855ee9d3be0531f7fc54 |

</details>
