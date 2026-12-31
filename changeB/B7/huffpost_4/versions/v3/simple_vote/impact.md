# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3600 | 507 |
| LF 覆盖 | 3353 → 5897 | 497 → 853 |
| LF 新增 / 丢失覆盖 | 2550 / 6 | 359 / 3 |
| 聚合输出 | 3308 → 5734 | 492 → 832 |
| 新增 / 丢失输出 | 2533 / 107 | 356 / 16 |
| 预测变化样本 | 2658 | 377 |
| 类别翻转 | 18 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 224 | 5 → 32 |
| 概率变化样本 | 2711 | 386 |
| 最大概率差的均值 | 0.150924 | 0.150528 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 39.88% |
| 全量 Macro-F1 | 35.52% | 55.46% |

验证集：修复 302 · 退化 10 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 16 | 6 |
| lf_world_state_authority | 802 | 121 |
| lf_business_workplace_lexicon | 1059 | 141 |
| lf_scitech_digital_science | 1460 | 202 |
| lf_world_crisis_lexicon | 802 | 113 |
| lf_business_founder_org | 413 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 120847e92c0166dc836aa31d146837721e9c1ee4497b9c5d0e8af9d713403fe4 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 8991c5363f58ad59f79bb9333a8f87e5ecf8ff8ee8e76836ce75b26008391944 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | ee8870a1c34ad12046628867432cc8f7851fed31254c4327545d9c88f602ba7d |

</details>
