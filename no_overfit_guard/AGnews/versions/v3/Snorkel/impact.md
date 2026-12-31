# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17227 | 2301 |
| LF 覆盖 | 41525 → 48156 | 4993 → 5876 |
| LF 新增 / 丢失覆盖 | 6631 / 0 | 883 / 0 |
| 聚合输出 | 41525 → 48156 | 4993 → 5876 |
| 新增 / 丢失输出 | 6631 / 0 | 883 / 0 |
| 预测变化样本 | 7326 | 937 |
| 类别翻转 | 695 | 54 |
| 投票未变但聚合预测变化 | 315 | 20 |
| LF 冲突 | 1571 → 2106 | 153 → 220 |
| 概率变化样本 | 48156 | 5876 |
| 最大概率差的均值 | 0.118695 | 0.123525 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.64% | 44.56% |
| 全量 Macro-F1 | 52.64% | 59.35% |

验证集：修复 854 · 退化 24 · 新增误标 78


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_score_game | 3276 | 604 |
| lf_world_intl_report | 6344 | 716 |
| lf_biz_corp_deal | 2219 | 319 |
| lf_tech_telecom_platform | 4920 | 520 |
| lf_biz_retail_holiday | 616 | 149 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d6f43fe7c528838433e61094b12a98134e5f54df06964418c8a4d3f8e021ae9c | 6a0d53890d9cb83d7e62f18cf93985ff3547269d96310aafdbeba1f196aea50f |
| results/lf_votes.csv | b928d3b65447bbfbdd5da7200348bc4de76ada7c387f9a001b2ef3530ca9b320 | c153ae047a5a23f0ada225104493fecc6b4c3bbbee7061877121e5312f83223a |
| Snorkel/weak_labels.csv | 92fe6e3b5ca86d781ffc8842f9e56c46e3b7fde4544db280c6bf353d30e852c7 | 93f9af241a814ebace027f3636bef99fe0e176903fa31b452c9605829297e20c |

</details>
