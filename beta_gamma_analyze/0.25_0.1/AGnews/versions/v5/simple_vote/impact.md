# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 24318 | 2810 |
| LF 覆盖 | 46899 → 56630 | 5884 → 6904 |
| LF 新增 / 丢失覆盖 | 9924 / 193 | 1053 / 33 |
| 聚合输出 | 45926 → 55005 | 5748 → 6688 |
| 新增 / 丢失输出 | 10144 / 1065 | 1083 / 143 |
| 预测变化样本 | 11502 | 1248 |
| 类别翻转 | 293 | 22 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1618 → 3658 | 193 → 393 |
| 概率变化样本 | 12864 | 1369 |
| 最大概率差的均值 | 0.087677 | 0.075190 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.82% | 51.11% |
| 全量 Macro-F1 | 58.79% | 65.48% |

验证集：修复 962 · 退化 87 · 新增误标 143


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_game_vocabulary | 489 | 135 |
| lf_new_tech_web_digital_services | 8636 | 907 |
| lf_new_business_corporate_terms | 9008 | 886 |
| lf_new_sports_injury_roster | 3089 | 521 |
| lf_new_business_market_movement | 9544 | 946 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2110e83a30a0bd6e4ff0160893eee15250db36da505b080faede416f8ae18e53 | 81a1bce063c90b140e7de06663b71a64260ec759c1e87fe862b87c2421ec7553 |
| results/lf_votes.csv | 3d938dc4ac6a8c64e6dc6e1aa55e4c2c85d758892791fab6768bf858dd12384e | 3cd7d997d628ddb520978b7807b7ef09bc6a0ce7552449b8af8840bf0c66da14 |
| simple_vote/weak_labels.csv | 86a6dc2a379f5287ddcc19e3b81ca895689d4ea2ee8715f6aaca746f1b4962e9 | 26f999a0108b0c7c33add4fedc4c504aae14190662aa69aa015a25518bbc3c3b |

</details>
