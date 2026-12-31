# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10725 | 1375 |
| LF 覆盖 | 13941 → 16380 | 1783 → 2065 |
| LF 新增 / 丢失覆盖 | 3059 / 620 | 357 / 75 |
| 聚合输出 | 13587 → 15977 | 1740 → 2020 |
| 新增 / 丢失输出 | 3215 / 825 | 379 / 99 |
| 预测变化样本 | 4111 | 487 |
| 类别翻转 | 71 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 777 | 70 → 91 |
| 概率变化样本 | 4294 | 520 |
| 最大概率差的均值 | 0.068261 | 0.066035 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 48.16% |
| 全量 Macro-F1 | 55.10% | 61.87% |

验证集：修复 317 · 退化 46 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1805 | 232 |
| lf_neg_mild_mediocrity | 1960 | 238 |
| lf_pos_warm_return_endorsement | 5222 | 723 |
| lf_pos_best_superlative | 2918 | 346 |
| lf_neg_turnaround_conclusion | 1461 | 170 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | ec7679cc7adfcaa4e1547d9d9a12ebdb72791a8950be9043ba0ed00bca49f767 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | bba65bf44695546611dbddad9ab7d8e7c972fce8b26da7f02148a014b7186910 |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | d0a207202ae3548cbc759b0f3b52a583a11b99f14671fe603f0c686e4280cdf0 |

</details>
