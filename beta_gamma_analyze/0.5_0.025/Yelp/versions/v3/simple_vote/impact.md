# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 17965 | 2337 |
| LF 覆盖 | 13941 → 21028 | 1783 → 2736 |
| LF 新增 / 丢失覆盖 | 7315 / 228 | 966 / 13 |
| 聚合输出 | 13587 → 19830 | 1740 → 2604 |
| 新增 / 丢失输出 | 7029 / 786 | 940 / 76 |
| 预测变化样本 | 7911 | 1032 |
| 类别翻转 | 96 | 16 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 2503 | 70 → 290 |
| 概率变化样本 | 8939 | 1151 |
| 最大概率差的均值 | 0.137996 | 0.142829 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 60.24% |
| 全量 Macro-F1 | 55.10% | 69.78% |

验证集：修复 772 · 退化 42 · 新增误标 184


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 2038 | 241 |
| lf_neg_mediocrity_phrase | 4623 | 581 |
| lf_pos_short_enthusiasm | 2643 | 373 |
| lf_neg_structural_complaint | 1516 | 195 |
| lf_pos_contrast_lexicon | 12527 | 1645 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 60a9c45093c4572754cc39df8bcdfd1a119191240f7a162cbab019b82101930f |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | dd35bb8e49564732becc3c9033f2bf4b9d1b83248e6ba08ca68abc85ad85996e |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | 43f4d682545041dd4a5f5fd67d0799a1d72519aa0ee7e3bf43fe60bfa349f977 |

</details>
