# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1122 | 186 |
| LF 覆盖 | 11062 → 11062 | 1611 → 1613 |
| LF 新增 / 丢失覆盖 | 89 / 89 | 18 / 16 |
| 聚合输出 | 10599 → 10532 | 1555 → 1558 |
| 新增 / 丢失输出 | 193 / 260 | 39 / 36 |
| 预测变化样本 | 460 | 76 |
| 类别翻转 | 7 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 710 → 872 | 82 → 97 |
| 概率变化样本 | 606 | 96 |
| 最大概率差的均值 | 0.020131 | 0.022632 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.22% | 80.22% |
| 全量 Macro-F1 | 82.34% | 83.61% |

验证集：修复 30 · 退化 30 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 198 | 30 |
| lf_neg_food_health_lexicon | 121 | 24 |
| lf_new_neg_booking_dispute | 494 | 76 |
| lf_new_neg_waste_resort | 75 | 12 |
| lf_new_neg_narrative_net | 327 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 05dac127c75984493c1ef8afd1781c0f333c2a369b79e96761c002ae26030dd5 | 59f8e0a7e1f09108faf49e8ea7e5d5813429b5b077dab854c9f8a894c67d06de |
| results/lf_votes.csv | 5c50723f0aee819b9d1707a6f3f083c423fe4d5b3a3a6625aa622e7fba891ca7 | 1109060e353d8838d96ee9fdf6e72ecd1a7a63baa0719af23cad74294bb55d62 |
| simple_vote/weak_labels.csv | c6c0654e8aa82a5306f1d7c3716b5b4897cd538ce5b3b98c4d419361bf4b6259 | 2fa87483f3afad0a85dcf47ebd84a11558f69dbbbd4276ce32086ff54fdcd4d2 |

</details>
