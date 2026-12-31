# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2351 | 352 |
| LF 覆盖 | 6212 → 6964 | 887 → 998 |
| LF 新增 / 丢失覆盖 | 752 / 0 | 111 / 0 |
| 聚合输出 | 5993 → 6725 | 853 → 965 |
| 新增 / 丢失输出 | 813 / 81 | 121 / 9 |
| 预测变化样本 | 894 | 130 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 354 → 476 | 51 → 71 |
| 概率变化样本 | 1006 | 150 |
| 最大概率差的均值 | 0.048006 | 0.049595 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.87% | 46.81% |
| 全量 Macro-F1 | 57.28% | 61.53% |

验证集：修复 97 · 退化 5 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_digital_platform_animal_lex | 997 | 151 |
| lf_sports_game_fan_context | 552 | 85 |
| lf_world_disaster_casualty_lex | 115 | 17 |
| lf_business_management_consumer_lex | 607 | 90 |
| lf_world_leader_reputation_lex | 149 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 622c5fdc1fcb4c4f0a9da385df6f61e5d5f8cccd7e840d506f765742fd3464cb | 7dd0a97596b8aa71b21f1509dfc41ba87e24af83845c9fe2f3e0a6cf9056e7be |
| results/lf_votes.csv | 95b208ef159719d037794dc6af86183e793c239dd597b6163e4a0f98cfb16dbd | 1574a1b7fa40e52427247ddceefbb5f4faf86ec17fecb9e4949db2984ff17479 |
| simple_vote/weak_labels.csv | 8cf132eceea62149dbfadfa66c09cbe0855960a042916f9db04b5435eebc9b35 | c90ca25f7dca96d21694956b53df7509634e655d91445da2abc9d92e7e61a498 |

</details>
