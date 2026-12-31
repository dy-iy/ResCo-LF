# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14860 | 1945 |
| LF 覆盖 | 13941 → 18907 | 1783 → 2434 |
| LF 新增 / 丢失覆盖 | 4966 / 0 | 651 / 0 |
| 聚合输出 | 13587 → 18199 | 1740 → 2335 |
| 新增 / 丢失输出 | 4963 / 351 | 640 / 45 |
| 预测变化样本 | 5335 | 686 |
| 类别翻转 | 21 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 1783 | 70 → 232 |
| 概率变化样本 | 6105 | 787 |
| 最大概率差的均值 | 0.091617 | 0.093678 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 54.13% |
| 全量 Macro-F1 | 55.10% | 65.30% |

验证集：修复 526 · 退化 28 · 新增误标 115


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_end_lexicon | 10166 | 1358 |
| lf_neg_decline_arc | 2262 | 292 |
| lf_pos_short_superlative | 1242 | 174 |
| lf_neg_lukewarm_price | 1535 | 197 |
| lf_neg_balanced_lexicon | 1797 | 193 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 16b210892da4a7078814a38e4713cd4d241e191cb75eaace060575709e9a85ca |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 6e8abf5882bafc9306d0177eca0eebf6c2b7df04260311e563b427271f891afb |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | eb3e346d87f07528b086674f502752cbc1054147f480a3ebbd5c19d1f85f6241 |

</details>
