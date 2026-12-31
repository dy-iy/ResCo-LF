# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3555 | 524 |
| LF 覆盖 | 3353 → 5762 | 497 → 856 |
| LF 新增 / 丢失覆盖 | 2409 / 0 | 359 / 0 |
| 聚合输出 | 3308 → 5516 | 492 → 817 |
| 新增 / 丢失输出 | 2341 / 133 | 349 / 24 |
| 预测变化样本 | 2487 | 373 |
| 类别翻转 | 13 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 328 | 5 → 49 |
| 概率变化样本 | 2612 | 391 |
| 最大概率差的均值 | 0.142076 | 0.148291 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 38.75% |
| 全量 Macro-F1 | 35.52% | 53.46% |

验证集：修复 284 · 退化 13 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_research_lex | 1937 | 291 |
| lf_world_geopolitics_lex | 573 | 80 |
| lf_business_workforce_lex | 918 | 126 |
| lf_world_justice_protest_lex | 516 | 85 |
| lf_business_founder_profile | 179 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 08bf07d97f513aa86a6a1b86fd80d8e10f416954dbf3f20366428c8195ac3ef6 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 2cff9c4fdbf950ea7de6b19873d6369728a1648abba8ae9e0688b7c858be1d4a |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 734dd62f0f65dc1e25d764ca3fd0e31ae32a2aebdd44053fe1e11afbe99be494 |

</details>
