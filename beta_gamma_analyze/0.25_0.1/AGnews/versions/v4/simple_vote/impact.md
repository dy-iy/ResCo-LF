# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15677 | 1909 |
| LF 覆盖 | 38920 → 46899 | 4788 → 5884 |
| LF 新增 / 丢失覆盖 | 7979 / 0 | 1096 / 0 |
| 聚合输出 | 38039 → 45926 | 4658 → 5748 |
| 新增 / 丢失输出 | 8082 / 195 | 1102 / 12 |
| 预测变化样本 | 8278 | 1114 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1372 → 1618 | 167 → 193 |
| 概率变化样本 | 8358 | 1132 |
| 最大概率差的均值 | 0.063636 | 0.069177 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.23% | 43.82% |
| 全量 Macro-F1 | 50.71% | 58.79% |

验证集：修复 1038 · 退化 7 · 新增误标 64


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
| simple_vote/metrics.json | 589b000e37612af43dd632ab3bd2d8a8e7f29a8758a67ea1e19e53cc29f8f65e | 2110e83a30a0bd6e4ff0160893eee15250db36da505b080faede416f8ae18e53 |
| results/lf_votes.csv | e7aa1cd411446e310d237e4047452e88f7067ba02beadbfde305ef7d2c0c8633 | 3d938dc4ac6a8c64e6dc6e1aa55e4c2c85d758892791fab6768bf858dd12384e |
| simple_vote/weak_labels.csv | 05addc61f9600813ef091f4d6e5811e205cec635dccdeb76003bc61a52b9bc33 | 86a6dc2a379f5287ddcc19e3b81ca895689d4ea2ee8715f6aaca746f1b4962e9 |

</details>
