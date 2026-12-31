# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4095 | 509 |
| LF 覆盖 | 21028 → 21488 | 2736 → 2770 |
| LF 新增 / 丢失覆盖 | 656 / 196 | 68 / 34 |
| 聚合输出 | 19830 → 20396 | 2604 → 2651 |
| 新增 / 丢失输出 | 939 / 373 | 101 / 54 |
| 预测变化样本 | 1373 | 167 |
| 类别翻转 | 61 | 12 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2503 → 2286 | 290 → 266 |
| 概率变化样本 | 1828 | 221 |
| 最大概率差的均值 | 0.024235 | 0.023753 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.24% | 62.58% |
| 全量 Macro-F1 | 69.78% | 72.62% |

验证集：修复 105 · 退化 16 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_contrast_lexicon | 766 | 102 |
| lf_neg_numeric_grievance_struct | 1524 | 190 |
| lf_neg_service_narrative_lex | 1257 | 165 |
| lf_neg_tail_verdict_lex | 1575 | 201 |
| lf_neg_price_value_lex | 590 | 74 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 60a9c45093c4572754cc39df8bcdfd1a119191240f7a162cbab019b82101930f | eb7a1fe77a36932b0cd86cb311a3822b675e972e4e18cb035a755c9c180c92de |
| results/lf_votes.csv | dd35bb8e49564732becc3c9033f2bf4b9d1b83248e6ba08ca68abc85ad85996e | 79519f3350811720bec1352426e37451708c4694590d1fa3942e9918b1ce3705 |
| simple_vote/weak_labels.csv | 43f4d682545041dd4a5f5fd67d0799a1d72519aa0ee7e3bf43fe60bfa349f977 | 088012703db18bb372b9b33e27ec48541befbf712615c790f110bb17cabcd8b6 |

</details>
