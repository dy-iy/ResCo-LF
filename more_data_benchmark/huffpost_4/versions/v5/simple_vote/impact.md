# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 870 | 120 |
| LF 覆盖 | 6094 → 6240 | 908 → 933 |
| LF 新增 / 丢失覆盖 | 153 / 7 | 26 / 1 |
| 聚合输出 | 5833 → 5991 | 874 → 901 |
| 新增 / 丢失输出 | 179 / 21 | 30 / 3 |
| 预测变化样本 | 200 | 34 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 367 → 376 | 47 → 46 |
| 概率变化样本 | 219 | 35 |
| 最大概率差的均值 | 0.010167 | 0.012489 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.87% | 43.21% |
| 全量 Macro-F1 | 57.04% | 58.53% |

验证集：修复 27 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 23 | 5 |
| lf_world_institutions_crisis_lex | 332 | 47 |
| lf_sports_season_roster_lex | 463 | 64 |
| lf_business_career_advice_lex | 28 | 4 |
| lf_business_money_consumer_lex | 30 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 84c9efe53db7611660c1d77bc750e9a7837381c7c4a08cc70e75b787deb5f107 | 34c9fbec5fbd2d1654f3bf9c0ba4c2a15d1e244ef6d898019b5a44d6fbaf9a04 |
| results/lf_votes.csv | f5fce7ee595b763841dabe8e70020baad7b2bc860fdbcfc8720dd1f713dc15c7 | 18bb06415f14a3cf9b686e0dedc6f97e49bd02a63b5a6ddb150af899f3cdc2dc |
| simple_vote/weak_labels.csv | 762a5b707bf3925b52d68009b6aeada40d9fa16f4315384fa0d8b1e335f49145 | d060842040935d26655dd2d154234fe6bc7236604f8bb54e6016fbc56bf92652 |

</details>
