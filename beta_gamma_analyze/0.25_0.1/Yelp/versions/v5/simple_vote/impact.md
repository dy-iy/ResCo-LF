# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10647 | 1381 |
| LF 覆盖 | 24575 → 25062 | 3148 → 3201 |
| LF 新增 / 丢失覆盖 | 605 / 118 | 64 / 11 |
| 聚合输出 | 22840 → 23558 | 2937 → 3032 |
| 新增 / 丢失输出 | 1273 / 555 | 158 / 63 |
| 预测变化样本 | 1869 | 223 |
| 类别翻转 | 41 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4442 → 4350 | 589 → 558 |
| 概率变化样本 | 3326 | 441 |
| 最大概率差的均值 | 0.030104 | 0.029526 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.42% | 71.08% |
| 全量 Macro-F1 | 76.68% | 78.64% |

验证集：修复 127 · 退化 26 · 新增误标 33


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
| simple_vote/metrics.json | 152f7171aad69f006d1e0b3c7e7d729b688061aee4fbbf0fb193c00e7734cfc6 | b4f9e9c5029a34116c37b8e7dead45faad6ea9d1381b5799419aa12f2197b8f1 |
| results/lf_votes.csv | 245bf3f5c36e6cc84e9044afcfb67515c3873134ae3754853d9085409b244c3c | a4aef32318bec45aa46448aa98cd3114f4780c14334560ac70bd5ee4ed60d95c |
| simple_vote/weak_labels.csv | a578f3e6ad9b6d33992567f03b7a0c4b2de992425d59cd6e16f4f8dfef2fdc59 | ff55fd3bc6e5571ccb4f909fb2efb3fdbe643bfc51938e0c5ca44acc4822b85a |

</details>
