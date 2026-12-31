# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 654 | 104 |
| LF 覆盖 | 3353 → 3742 | 497 → 551 |
| LF 新增 / 丢失覆盖 | 424 / 35 | 65 / 11 |
| 聚合输出 | 3353 → 3742 | 497 → 551 |
| 新增 / 丢失输出 | 424 / 35 | 65 / 11 |
| 预测变化样本 | 471 | 78 |
| 类别翻转 | 12 | 2 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 48 → 61 | 5 → 7 |
| 概率变化样本 | 3777 | 562 |
| 最大概率差的均值 | 0.017312 | 0.018089 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 27.48% |
| 全量 Macro-F1 | 35.66% | 41.96% |

验证集：修复 62 · 退化 4 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 8 | 5 |
| lf_sports_play | 51 | 7 |
| lf_world_geo_lexicon | 597 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 08ffe67a803270b2ea1e2801d5dd3d130c9b9f59d40a2a1b5e5cfccf395f6fa3 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 71f907adf22b403482d733e6dc9d5635e13feccabdc8a1a96c2c144a3acf9770 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 31dfac2a067cfd7ef71e07f1b5857083ae07c250d95d851cac811d3f816f1d65 |

</details>
