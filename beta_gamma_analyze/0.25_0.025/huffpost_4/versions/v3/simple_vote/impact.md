# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1576 | 229 |
| LF 覆盖 | 3353 → 4426 | 497 → 654 |
| LF 新增 / 丢失覆盖 | 1073 / 0 | 157 / 0 |
| 聚合输出 | 3308 → 4319 | 492 → 645 |
| 新增 / 丢失输出 | 1068 / 57 | 159 / 6 |
| 预测变化样本 | 1125 | 165 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 133 | 5 → 13 |
| 概率变化样本 | 1153 | 167 |
| 最大概率差的均值 | 0.063761 | 0.065307 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 31.56% |
| 全量 Macro-F1 | 35.52% | 45.86% |

验证集：修复 141 · 退化 4 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_platform_science | 747 | 106 |
| lf_world_unrest_rights | 202 | 34 |
| lf_world_korea_peninsula | 113 | 18 |
| lf_business_founder_marketing | 289 | 36 |
| lf_business_jobs_market | 254 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 38cfe65ed688eda0999114223d4b3442a07bfbddc45a26a47ad418e0546aeef1 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 70fdfc114f04004ec5abd155d103f51ca9ccdf8f4a1d7db6af5cac34073d5961 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 38c1cfa6ed285c6719348e6afc6d00ba7b60550514f26f5d89f2b90532d6af3c |

</details>
