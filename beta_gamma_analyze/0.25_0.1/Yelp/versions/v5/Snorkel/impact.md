# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10647 | 1381 |
| LF 覆盖 | 24575 → 25062 | 3148 → 3201 |
| LF 新增 / 丢失覆盖 | 605 / 118 | 64 / 11 |
| 聚合输出 | 24575 → 25062 | 3148 → 3201 |
| 新增 / 丢失输出 | 605 / 118 | 64 / 11 |
| 预测变化样本 | 1739 | 203 |
| 类别翻转 | 1016 | 128 |
| 投票未变但聚合预测变化 | 285 | 41 |
| LF 冲突 | 4442 → 4350 | 589 → 558 |
| 概率变化样本 | 19361 | 2493 |
| 最大概率差的均值 | 0.055483 | 0.054206 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.29% | 72.68% |
| 全量 Macro-F1 | 77.65% | 78.44% |

验证集：修复 116 · 退化 63 · 新增误标 76


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 890 | 131 |
| lf_pos_endweighted_lex | 692 | 90 |
| lf_neg_low_star_explicit | 1248 | 140 |
| lf_pos_friendly_overall_balance | 7729 | 1031 |
| lf_neg_accountability_narrative | 1070 | 130 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9d79e43feb1d2418b49b34fae7e899d8accb1f5a3eba5c385fb87963f5950b3e | fcf00f8f71cf8cb084c4c886ad507e793cfc663e33a468f387d992749934880a |
| results/lf_votes.csv | 245bf3f5c36e6cc84e9044afcfb67515c3873134ae3754853d9085409b244c3c | a4aef32318bec45aa46448aa98cd3114f4780c14334560ac70bd5ee4ed60d95c |
| Snorkel/weak_labels.csv | eba54bbcd65aa9e01e7a112f17c833b434b9d470ffec33ac8c863b5cb578e1d1 | 6ddd494045bd3af402bc79d457d6e448870cadfb8fd428696a6959f5fb25f77d |

</details>
