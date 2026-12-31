# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 494 | 66 |
| LF 覆盖 | 3006 → 3185 | 363 → 393 |
| LF 新增 / 丢失覆盖 | 246 / 67 | 37 / 7 |
| 聚合输出 | 2944 → 3112 | 352 → 383 |
| 新增 / 丢失输出 | 255 / 87 | 40 / 9 |
| 预测变化样本 | 343 | 50 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 91 → 109 | 14 → 16 |
| 概率变化样本 | 360 | 51 |
| 最大概率差的均值 | 0.020379 | 0.023709 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.04% | 29.20% |
| 全量 Macro-F1 | 40.04% | 42.23% |

验证集：修复 27 · 退化 4 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 18 | 4 |
| lf_pos_lexicon_balance | 356 | 47 |
| lf_neg_no_fresh_idea | 53 | 8 |
| lf_pos_universal_endorsement | 74 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4b44d99fd6a7d40bb0e28176b1e1e824aaa6e1f6dc88b4e37dfbdb409527bfa2 | 514ff2a4347a837e897bf9060f37cca52317313d2769ffbd4385f91bfd95e375 |
| results/lf_votes.csv | 537268da97529004a173f58d6abc02c57b582aace04161c5b84ba41aa16eeb61 | 3c7401004e0071d54c9c61571ba10143954455553414a3367179b034ed8840e5 |
| simple_vote/weak_labels.csv | 421cf9c431ae63ec2dcb485905027766700fd57c339ecab212b5ad9df57678df | 15f7642671a58685ddc7480ca852933df4b5ef9718fa6850384142bd3181fb6c |

</details>
