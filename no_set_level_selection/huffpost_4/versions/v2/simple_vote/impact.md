# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 654 | 104 |
| LF 覆盖 | 3353 → 3742 | 497 → 551 |
| LF 新增 / 丢失覆盖 | 424 / 35 | 65 / 11 |
| 聚合输出 | 3308 → 3687 | 492 → 545 |
| 新增 / 丢失输出 | 434 / 55 | 67 / 14 |
| 预测变化样本 | 489 | 81 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 61 | 5 → 7 |
| 概率变化样本 | 492 | 82 |
| 最大概率差的均值 | 0.027505 | 0.031938 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 27.27% |
| 全量 Macro-F1 | 35.52% | 41.74% |

验证集：修复 62 · 退化 5 · 新增误标 5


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
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | d6b6a088b02e9a389fe81fa32a14a94aaa05fb3ead16d02a7e505bca2ffd0e47 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 71f907adf22b403482d733e6dc9d5635e13feccabdc8a1a96c2c144a3acf9770 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 76db5363e48227a0800edf4f9ca23b21e2512c24cbaec9838fed63db8aaeaf69 |

</details>
