# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1481 | 197 |
| LF 覆盖 | 3353 → 4403 | 497 → 635 |
| LF 新增 / 丢失覆盖 | 1050 / 0 | 138 / 0 |
| 聚合输出 | 3308 → 4311 | 492 → 623 |
| 新增 / 丢失输出 | 1052 / 49 | 138 / 7 |
| 预测变化样本 | 1101 | 145 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 110 | 5 → 14 |
| 概率变化样本 | 1115 | 147 |
| 最大概率差的均值 | 0.062351 | 0.057434 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 30.81% |
| 全量 Macro-F1 | 35.52% | 44.36% |

验证集：修复 125 · 退化 2 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise_lex | 631 | 83 |
| lf_tech_science_cluster | 522 | 68 |
| lf_world_geopol_broad | 340 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 31ebf4c9cdceca113fb84448a2981269510675b2cb7fa84988d83dc7eba77d40 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 7f185edea2b00b65f00f4ad3dbf6692e580214ad5f35b21ade41a4d4ea997967 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 370f598979ed8f6ff9990d3f87720d564276417b78175cefb647f573363715b4 |

</details>
