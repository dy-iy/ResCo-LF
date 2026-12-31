# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 22736 | 2924 |
| LF 覆盖 | 13941 → 24301 | 1783 → 3105 |
| LF 新增 / 丢失覆盖 | 10360 / 0 | 1322 / 0 |
| 聚合输出 | 13587 → 22460 | 1740 → 2871 |
| 新增 / 丢失输出 | 9505 / 632 | 1214 / 83 |
| 预测变化样本 | 10243 | 1318 |
| 类别翻转 | 106 | 21 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 4351 | 70 → 588 |
| 概率变化样本 | 12180 | 1584 |
| 最大概率差的均值 | 0.181767 | 0.187951 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 66.08% |
| 全量 Macro-F1 | 55.10% | 74.37% |

验证集：修复 1008 · 退化 56 · 新增误标 227


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_endweighted_lex | 5035 | 604 |
| lf_neg_mixed_expectation | 3914 | 521 |
| lf_pos_endweighted_lex | 15478 | 2006 |
| lf_neg_food_service_failure | 5230 | 702 |
| lf_pos_short_superlative | 882 | 129 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 5c5e09be78d33330c8efb482a29a376cdd8db08b66b1071ef61fce01ba0022bd |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 33d9cc216f18a121be9ca24c6758cdb8e4d5ba5d2b76a5e4bbd7b8e6669e6117 |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | 02845c0aa7b82d51ca57ebfe5e81907f05e71c094c038eefc4ba7e31f76debc4 |

</details>
