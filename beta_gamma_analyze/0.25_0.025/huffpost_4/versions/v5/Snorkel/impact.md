# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1298 | 201 |
| LF 覆盖 | 4770 → 5402 | 699 → 798 |
| LF 新增 / 丢失覆盖 | 632 / 0 | 99 / 0 |
| 聚合输出 | 4770 → 5402 | 699 → 798 |
| 新增 / 丢失输出 | 632 / 0 | 99 / 0 |
| 预测变化样本 | 688 | 107 |
| 类别翻转 | 56 | 8 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 158 → 238 | 21 → 33 |
| 概率变化样本 | 5402 | 798 |
| 最大概率差的均值 | 0.044264 | 0.048494 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.92% | 37.73% |
| 全量 Macro-F1 | 48.38% | 52.19% |

验证集：修复 77 · 退化 6 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_foreign_geography | 296 | 29 |
| lf_biz_workplace_career | 465 | 82 |
| lf_scitech_nature_research | 348 | 53 |
| lf_biz_trade_policy | 166 | 32 |
| lf_world_leader_attack | 45 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 72ef936b4048380807048dc986520b547ee694024fee850009451ea5c8fe80f7 | 8f53ce1a25d4eadcbb4aae3cea2468e9075c8c81df66f11c8135274a115342b5 |
| results/lf_votes.csv | 5c783155dc837fa7821d4db21c356b7c13594ecad189688707a8ca28331a0986 | c65b048abcf2ec1fe727114082e49dacb7614e1d54d6e7ecab127756fc08dba0 |
| Snorkel/weak_labels.csv | 4d8b2c6cd0ca341794053ce7891384132fec7c9696682c41618fe69a46916169 | 215f39e5f9a670809790e786da6ac26b29a938151c989f89938689104b5e8407 |

</details>
