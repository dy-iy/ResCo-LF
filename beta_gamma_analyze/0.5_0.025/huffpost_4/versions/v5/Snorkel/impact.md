# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2351 | 352 |
| LF 覆盖 | 6212 → 6964 | 887 → 998 |
| LF 新增 / 丢失覆盖 | 752 / 0 | 111 / 0 |
| 聚合输出 | 6212 → 6964 | 887 → 998 |
| 新增 / 丢失输出 | 752 / 0 | 111 / 0 |
| 预测变化样本 | 841 | 126 |
| 类别翻转 | 89 | 15 |
| 投票未变但聚合预测变化 | 24 | 4 |
| LF 冲突 | 354 → 476 | 51 → 71 |
| 概率变化样本 | 6129 | 888 |
| 最大概率差的均值 | 0.071908 | 0.073827 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.83% | 47.77% |
| 全量 Macro-F1 | 57.84% | 62.12% |

验证集：修复 98 · 退化 6 · 新增误标 27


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
| Snorkel/metrics.json | bbe08aec9d4687fa2248d70cdd185ed761ceaf600546e474969ea7f2a6af0545 | d310bba251da3f43f0bc6d6a9e3dad99652ad09476b2957ce86ff9cc66c60c8b |
| results/lf_votes.csv | 95b208ef159719d037794dc6af86183e793c239dd597b6163e4a0f98cfb16dbd | 1574a1b7fa40e52427247ddceefbb5f4faf86ec17fecb9e4949db2984ff17479 |
| Snorkel/weak_labels.csv | 39cac58e25e2d7b67a99ed34ba0d9cc523fa6e5a8e0b4989c4015dae88e0290c | b65fad0287c7627057e392bc458edad0dea996076e40baba7221309ef9cd5f55 |

</details>
