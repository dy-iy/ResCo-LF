# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3441 | 492 |
| LF 覆盖 | 3353 → 5664 | 497 → 823 |
| LF 新增 / 丢失覆盖 | 2326 / 15 | 331 / 5 |
| 聚合输出 | 3308 → 5491 | 492 → 798 |
| 新增 / 丢失输出 | 2280 / 97 | 322 / 16 |
| 预测变化样本 | 2382 | 338 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 226 | 5 → 36 |
| 概率变化样本 | 2478 | 358 |
| 最大概率差的均值 | 0.136547 | 0.137413 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 39.29% |
| 全量 Macro-F1 | 35.52% | 54.33% |

验证集：修复 288 · 退化 7 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 31 | 6 |
| lf_business_work_lex | 1827 | 254 |
| lf_world_crisis_rights_lex | 626 | 105 |
| lf_tech_science_mixed_lex | 831 | 117 |
| lf_world_korea_peninsula_geo | 320 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | c728fff25e25a0d7290c7802a59c83ce7fe7ebd1926c62694f5f664110ca8cbf |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | d81b98b873137f40d4ba2e9a9ef1a91b3caa9d98d8d2705f857e8a3de060d9e5 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | d09f516f35224a6c78bbdaa44ffe9e398ab14f2c061f6ba5ae546f0ee101706c |

</details>
