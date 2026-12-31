# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1951 | 376 |
| LF 覆盖 | 961 → 2589 | 77 → 423 |
| LF 新增 / 丢失覆盖 | 1652 / 24 | 350 / 4 |
| 聚合输出 | 953 → 2583 | 76 → 421 |
| 新增 / 丢失输出 | 1656 / 26 | 350 / 5 |
| 预测变化样本 | 1683 | 356 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 40 | 2 → 3 |
| 概率变化样本 | 1701 | 356 |
| 最大概率差的均值 | 0.074387 | 0.111423 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 26.22% |
| 全量 Macro-F1 | 18.97% | 58.04% |

验证集：修复 351 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 37 | 7 |
| lf_giveaway_funnel_structure | 112 | 11 |
| lf_bonus_code_giveaway | 31 | 8 |
| lf_critical_reaction | 788 | 203 |
| lf_conversational_question | 1079 | 180 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | 2d15ba12fff25f87a20f790112ac6d0a5f401bed0429f87f37ec945565085bc7 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | dab3b0ec602334adbad70f8025914964db2e1967689dda2a339cce1ffec269e8 |

</details>
