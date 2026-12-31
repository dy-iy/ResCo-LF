# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2103 | 290 |
| LF 覆盖 | 3079 → 4653 | 417 → 660 |
| LF 新增 / 丢失覆盖 | 1576 / 2 | 244 / 1 |
| 聚合输出 | 3077 → 4642 | 415 → 660 |
| 新增 / 丢失输出 | 1576 / 11 | 246 / 1 |
| 预测变化样本 | 1587 | 247 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 47 | 3 → 2 |
| 概率变化样本 | 1612 | 248 |
| 最大概率差的均值 | 0.070287 | 0.076935 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 41.20% |
| 全量 Macro-F1 | 57.80% | 74.50% |

验证集：修复 246 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_short_colloquial_banter | 1951 | 270 |
| lf_obfuscated_link_reward | 15 | 4 |
| lf_search_bait_money_pitch | 86 | 6 |
| lf_curious_challenge_question | 51 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | 0ed719eaebec2b6f567b2abfe8a0e795967526a7e970f8f0971077d051b1a54d |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | d5e5338a5282babbbc4755a049807d6950a1634f93823c0bcbb2673948e1d75e |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | 2673ddb6ad79b556192cbe51b528809e637ad233e897f9d1a68496f0006a22bf |

</details>
