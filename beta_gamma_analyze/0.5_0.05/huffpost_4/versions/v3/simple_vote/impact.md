# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3505 | 515 |
| LF 覆盖 | 3353 → 5668 | 497 → 833 |
| LF 新增 / 丢失覆盖 | 2315 / 0 | 339 / 3 |
| 聚合输出 | 3308 → 5480 | 492 → 812 |
| 新增 / 丢失输出 | 2268 / 96 | 333 / 13 |
| 预测变化样本 | 2366 | 348 |
| 类别翻转 | 2 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 249 | 5 → 31 |
| 概率变化样本 | 2475 | 364 |
| 最大概率差的均值 | 0.135838 | 0.140186 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 39.29% |
| 全量 Macro-F1 | 35.52% | 53.68% |

验证集：修复 288 · 退化 7 · 新增误标 47


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 4 | 5 |
| lf_world_geopolitics_lex | 747 | 96 |
| lf_business_economy_lex | 1674 | 240 |
| lf_scitech_research_lex | 1136 | 182 |
| lf_business_workplace_lex | 86 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | a31d2f0011bb4f091c56e33d821711ddbc217c6e4692c97c7bb4a803bd47f3ad |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 6dc6e7aecdc4007b0188cd51f02d062bf38e008854381aacffe613e750bf20ec |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | a6f8746f31ca2bac4a7c686abab28e4bf39204b7b9d2d2a7e0c2aeaaeef7ec85 |

</details>
