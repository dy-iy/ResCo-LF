# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 24318 | 2810 |
| LF 覆盖 | 46899 → 56630 | 5884 → 6904 |
| LF 新增 / 丢失覆盖 | 9924 / 193 | 1053 / 33 |
| 聚合输出 | 46899 → 56630 | 5884 → 6904 |
| 新增 / 丢失输出 | 9924 / 193 | 1053 / 33 |
| 预测变化样本 | 11789 | 1262 |
| 类别翻转 | 1672 | 176 |
| 投票未变但聚合预测变化 | 211 | 17 |
| LF 冲突 | 1618 → 3658 | 193 → 393 |
| 概率变化样本 | 56820 | 6935 |
| 最大概率差的均值 | 0.126565 | 0.118216 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.55% | 51.84% |
| 全量 Macro-F1 | 59.39% | 65.69% |

验证集：修复 982 · 退化 107 · 新增误标 238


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
| Snorkel/metrics.json | 9f52b9496016b10f619e47ffc3828434fdfa4fd6cea99f78e4a5065534be2f6e | 8b73c44a881bfa7ea1d3a204fe9405b891ca1e1347c235df662728614d712516 |
| results/lf_votes.csv | 3d938dc4ac6a8c64e6dc6e1aa55e4c2c85d758892791fab6768bf858dd12384e | 3cd7d997d628ddb520978b7807b7ef09bc6a0ce7552449b8af8840bf0c66da14 |
| Snorkel/weak_labels.csv | e548e1f5f4f79a00ff114342bbc0c6b0a07dcc6e06116d9df3b204e173f1b212 | 81dd69fb5ea1c19e9141d65a4b8fd931829052ef29f0c3e5a10c022e4746814c |

</details>
