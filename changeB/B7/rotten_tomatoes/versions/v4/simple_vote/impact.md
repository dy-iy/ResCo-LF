# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1622 | 247 |
| LF 覆盖 | 2551 → 3241 | 293 → 399 |
| LF 新增 / 丢失覆盖 | 740 / 50 | 118 / 12 |
| 聚合输出 | 2521 → 3169 | 291 → 390 |
| 新增 / 丢失输出 | 739 / 91 | 117 / 18 |
| 预测变化样本 | 835 | 136 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 43 → 112 | 4 → 12 |
| 概率变化样本 | 862 | 138 |
| 最大概率差的均值 | 0.049797 | 0.063850 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.38% | 31.55% |
| 全量 Macro-F1 | 35.91% | 45.46% |

验证集：修复 94 · 退化 7 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 17 | 3 |
| lf_pos_lexicon_balance | 89 | 16 |
| lf_neg_quality_negation | 2 | 4 |
| lf_new_neg_defect_lexicon | 808 | 98 |
| lf_new_pos_warmth_lexicon | 642 | 104 |
| lf_new_neg_short_verdict | 81 | 16 |
| lf_new_pos_recommend_pattern | 142 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb429b4198789164f0feddc9d6dde702de9e789021d5a24d63940b5a6e766047 | 3465948fd4fa69d72958994f1647b6eeddcf2e99c19dfb79c69c0cdccf4ea0fc |
| results/lf_votes.csv | 139fcc3dc8d5ef54ff10a9571c4ce5acd01240330a5347f65cc24f215acd5dcf | 7cfe992546f2ab67ed401bc2cbf9eaee10422c8057e95a0ba6f0ec68d03aaf58 |
| simple_vote/weak_labels.csv | ba7b70dd6432e2622bac3315b731d2084444e0d11bf5de17f78844ce1308cf4b | a15514488c99cd1fa4d69bce0ef097ae80b775aacfb35e62b87c73e09730eaee |

</details>
