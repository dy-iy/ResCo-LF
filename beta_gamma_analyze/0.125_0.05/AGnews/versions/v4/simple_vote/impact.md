# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20096 | 2522 |
| LF 覆盖 | 47679 → 52702 | 5885 → 6600 |
| LF 新增 / 丢失覆盖 | 5796 / 773 | 793 / 78 |
| 聚合输出 | 46012 → 51162 | 5675 → 6392 |
| 新增 / 丢失输出 | 6434 / 1284 | 859 / 142 |
| 预测变化样本 | 7912 | 1019 |
| 类别翻转 | 194 | 18 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2523 → 2576 | 284 → 312 |
| 概率变化样本 | 8377 | 1065 |
| 最大概率差的均值 | 0.059125 | 0.060785 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.77% | 48.63% |
| 全量 Macro-F1 | 57.42% | 62.70% |

验证集：修复 785 · 退化 81 · 新增误标 92


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 2988 | 320 |
| lf_tech_online_services | 5092 | 613 |
| lf_sports_team_coach | 5719 | 840 |
| lf_world_agency_official | 5131 | 601 |
| lf_business_deal_money | 1908 | 217 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9f1a240ba798247bb7af840521910794aee6284fbfacddf57915822c5e23afc7 | 505c2ea12083e5ab837dc92d2932023aadfdab87829600f86c54cb41e065716e |
| results/lf_votes.csv | fd501f6702c1c70880542cdde2631372209f25cfcf6590a302c4ac2ee0d49cd9 | 05768705873f01ecf3f094c14440e1db262383951dc0a1082347a788d73c2a00 |
| simple_vote/weak_labels.csv | 4bdc06d140b102f3d123b67c5dbb7d39a36b162e890750799943fb25776d648f | e8825c552cef7321bf94b874a4eebd303cc885e9ce62a155177ff3deefd87a24 |

</details>
