# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1122 | 186 |
| LF 覆盖 | 11062 → 11062 | 1611 → 1613 |
| LF 新增 / 丢失覆盖 | 89 / 89 | 18 / 16 |
| 聚合输出 | 11062 → 11062 | 1611 → 1613 |
| 新增 / 丢失输出 | 89 / 89 | 18 / 16 |
| 预测变化样本 | 271 | 42 |
| 类别翻转 | 93 | 8 |
| 投票未变但聚合预测变化 | 23 | 1 |
| LF 冲突 | 710 → 872 | 82 → 97 |
| 概率变化样本 | 7125 | 1057 |
| 最大概率差的均值 | 0.011243 | 0.011679 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.68% | 82.68% |
| 全量 Macro-F1 | 83.40% | 84.06% |

验证集：修复 15 · 退化 15 · 新增误标 11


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
| Snorkel/metrics.json | 852202f349b8f003b374661a23adaa6697d2f54da9b918dba5fa648296db0c2a | ca027f89d0744b0a481f29656e8af083786beac4d21bb164f9496f68d1bec819 |
| results/lf_votes.csv | 5c50723f0aee819b9d1707a6f3f083c423fe4d5b3a3a6625aa622e7fba891ca7 | 1109060e353d8838d96ee9fdf6e72ecd1a7a63baa0719af23cad74294bb55d62 |
| Snorkel/weak_labels.csv | 4b0aa91e6cb5411667d8181e47be6226e26c8ec5a1d6df9e68fba813721c359c | 15ebe2b2249533b0544555a49338ef2b29f2d740fba34202a63b1a651a6b5afd |

</details>
