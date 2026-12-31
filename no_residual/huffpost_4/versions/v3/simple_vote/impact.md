# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1059 | 152 |
| LF 覆盖 | 4452 → 4818 | 657 → 706 |
| LF 新增 / 丢失覆盖 | 384 / 18 | 53 / 4 |
| 聚合输出 | 4329 → 4682 | 636 → 686 |
| 新增 / 丢失输出 | 398 / 45 | 56 / 6 |
| 预测变化样本 | 446 | 63 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 151 → 174 | 25 → 27 |
| 概率变化样本 | 454 | 65 |
| 最大概率差的均值 | 0.024707 | 0.024378 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.38% | 33.12% |
| 全量 Macro-F1 | 43.23% | 48.05% |

验证集：修复 55 · 退化 4 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_events | 28 | 8 |
| lf_world_foreign_incident | 411 | 67 |
| lf_world_intl_institutions | 201 | 23 |
| lf_tech_science_lexicon | 257 | 35 |
| lf_sports_roster_moves | 202 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0d8db09e524274b91f7f21f4c6e5f76b053d5c3ba64618d648e2c7d06c3e99d1 | 1c63bbe4705f06192f225cdedc311db3e3c982e8e4244ebe27f04b30eb71c5fe |
| results/lf_votes.csv | e30455de2cbc7c450b1b68778f0fed14a1a9c8b9efaa235e97a78cdc735202b8 | 38d1c62aa0bd215b4c5f6f9da817d6c9c48e2a31c61590aa69cb008a83a831b4 |
| simple_vote/weak_labels.csv | 1fd20003b40e5186009294f480c939adeeb94de64c49d49809ea0a3cba623916 | 4d9f25aa3f0336c06fe9fd82da736fe3daa665ad3fb3bfbe820424d4e0bfabf1 |

</details>
