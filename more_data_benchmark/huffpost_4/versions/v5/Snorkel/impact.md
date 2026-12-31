# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 870 | 120 |
| LF 覆盖 | 6094 → 6240 | 908 → 933 |
| LF 新增 / 丢失覆盖 | 153 / 7 | 26 / 1 |
| 聚合输出 | 6094 → 6240 | 908 → 933 |
| 新增 / 丢失输出 | 153 / 7 | 26 / 1 |
| 预测变化样本 | 182 | 32 |
| 类别翻转 | 22 | 5 |
| 投票未变但聚合预测变化 | 1 | 1 |
| LF 冲突 | 367 → 376 | 47 → 46 |
| 概率变化样本 | 6090 | 905 |
| 最大概率差的均值 | 0.029310 | 0.031765 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.94% | 44.18% |
| 全量 Macro-F1 | 57.83% | 59.18% |

验证集：修复 26 · 退化 3 · 新增误标 4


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
| Snorkel/metrics.json | c2a81a221943f77d53ce0cde61be3aafdccc02171a26e77829cb6d0b426039b2 | fcf7f9be1d7040fee4aace5c9be0f25e31cad4bace8ddd3a93669d28930212d6 |
| results/lf_votes.csv | f5fce7ee595b763841dabe8e70020baad7b2bc860fdbcfc8720dd1f713dc15c7 | 18bb06415f14a3cf9b686e0dedc6f97e49bd02a63b5a6ddb150af899f3cdc2dc |
| Snorkel/weak_labels.csv | 25183ed228524b2e345117752dd3503237a8c7a34c6a83d77358c3c9067f0cb4 | 68e08b40e75872c870fc938b07a014ac53e77440776474b67cf2fe744fcfbc2d |

</details>
