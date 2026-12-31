# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15677 | 1909 |
| LF 覆盖 | 38920 → 46899 | 4788 → 5884 |
| LF 新增 / 丢失覆盖 | 7979 / 0 | 1096 / 0 |
| 聚合输出 | 38920 → 46899 | 4788 → 5884 |
| 新增 / 丢失输出 | 7979 / 0 | 1096 / 0 |
| 预测变化样本 | 8189 | 1106 |
| 类别翻转 | 210 | 10 |
| 投票未变但聚合预测变化 | 32 | 2 |
| LF 冲突 | 1372 → 1618 | 167 → 193 |
| 概率变化样本 | 46899 | 5884 |
| 最大概率差的均值 | 0.106341 | 0.110662 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.98% | 44.55% |
| 全量 Macro-F1 | 51.43% | 59.39% |

验证集：修复 1033 · 退化 4 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_scoreline_pattern | 4118 | 705 |
| lf_world_violence_officials | 6282 | 511 |
| lf_sports_game_vocabulary | 4107 | 604 |
| lf_business_bankruptcy_labor | 1214 | 129 |
| lf_business_macro_indicators | 1513 | 210 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2b96561e1ad818bed95b14c794d814dce5da51502ca3816ecefac26520dc18f3 | 9f52b9496016b10f619e47ffc3828434fdfa4fd6cea99f78e4a5065534be2f6e |
| results/lf_votes.csv | e7aa1cd411446e310d237e4047452e88f7067ba02beadbfde305ef7d2c0c8633 | 3d938dc4ac6a8c64e6dc6e1aa55e4c2c85d758892791fab6768bf858dd12384e |
| Snorkel/weak_labels.csv | fc60515805907d66e3673f6a204c3b8a9c2a0c5c678a4ed24f03c00c9e5e468e | e548e1f5f4f79a00ff114342bbc0c6b0a07dcc6e06116d9df3b204e173f1b212 |

</details>
