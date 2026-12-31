# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 78 | 17 |
| LF 覆盖 | 3353 → 3381 | 497 → 493 |
| LF 新增 / 丢失覆盖 | 40 / 12 | 6 / 10 |
| 聚合输出 | 3308 → 3332 | 492 → 488 |
| 新增 / 丢失输出 | 43 / 19 | 6 / 10 |
| 预测变化样本 | 62 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 51 | 5 → 5 |
| 概率变化样本 | 63 | 16 |
| 最大概率差的均值 | 0.003375 | 0.006441 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 24.42% |
| 全量 Macro-F1 | 35.52% | 36.21% |

验证集：修复 6 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 6 | 5 |
| lf_sports_play | 14 | 5 |
| lf_world_geopolitics_lex | 59 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | a9937ed9d713644069c8b8233eff3f041191405e8e0177373f66f8cba5479326 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | b6b977e76d06c92cc018b6e1b218d8bd30e22ec103f7c957d5dd70e13deb6fd9 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | f23c6f1b280d5abbbd0b15ee0b9fd6fd771ad80a917f83362bb853de416963e3 |

</details>
