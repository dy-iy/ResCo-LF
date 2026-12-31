# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15210 | 2028 |
| LF 覆盖 | 40509 → 47099 | 4826 → 5801 |
| LF 新增 / 丢失覆盖 | 6720 / 130 | 1003 / 28 |
| 聚合输出 | 39530 → 45799 | 4726 → 5668 |
| 新增 / 丢失输出 | 6896 / 627 | 1025 / 83 |
| 预测变化样本 | 7529 | 1117 |
| 类别翻转 | 6 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1655 → 2391 | 162 → 216 |
| 概率变化样本 | 8013 | 1153 |
| 最大概率差的均值 | 0.057424 | 0.068647 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.84% | 43.17% |
| 全量 Macro-F1 | 51.38% | 58.54% |

验证集：修复 918 · 退化 39 · 新增误标 116


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 344 | 72 |
| lf_scitech_web_online_game | 6458 | 764 |
| lf_world_officials_casualties | 5745 | 636 |
| lf_biz_retail_consumer_lex | 1288 | 253 |
| lf_sports_incident_league | 306 | 134 |
| lf_sports_team_coach_lex | 1315 | 203 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3a79894c6168f4a2ac25556c60e1c1874798a9b887288f6b1306886919e2ba62 | 484d04bdc3910961baf97d1baa5ac6176cd2cf9854933e1532872fd6866b3d9d |
| results/lf_votes.csv | a492d6401b1b47752ba033a8c866ad2fc33e990fee1dc8164f98528e2e9fcab9 | f6ae753dd8e1859e63c506539706d5ed25d237aa57ede9659c550d2ffc41dbf5 |
| simple_vote/weak_labels.csv | ab9773b9adf4ca70defaff82ac2c64b187b31bfa5f99e0400cb859f7e300b93b | 5284b257d44a26d936790a1959ca59adf46e408b7834d2d527a4703d03d5bc76 |

</details>
