# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2589 | 388 |
| LF 覆盖 | 961 → 3079 | 77 → 417 |
| LF 新增 / 丢失覆盖 | 2143 / 25 | 346 / 6 |
| 聚合输出 | 953 → 3077 | 76 → 415 |
| 新增 / 丢失输出 | 2149 / 25 | 346 / 7 |
| 预测变化样本 | 2175 | 354 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 37 | 2 → 3 |
| 概率变化样本 | 2193 | 354 |
| 最大概率差的均值 | 0.096094 | 0.110799 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 25.84% |
| 全量 Macro-F1 | 18.97% | 57.80% |

验证集：修复 347 · 退化 4 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 37 | 7 |
| lf_giveaway_funnel_structure | 112 | 11 |
| lf_bonus_code_giveaway | 31 | 8 |
| lf_critical_reaction | 788 | 203 |
| lf_personal_opinion_stance | 1854 | 207 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 |

</details>
