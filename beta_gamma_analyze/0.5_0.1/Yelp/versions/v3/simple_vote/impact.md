# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12098 | 1556 |
| LF 覆盖 | 13941 → 18250 | 1783 → 2353 |
| LF 新增 / 丢失覆盖 | 4867 / 558 | 623 / 53 |
| 聚合输出 | 13587 → 17607 | 1740 → 2287 |
| 新增 / 丢失输出 | 5093 / 1073 | 655 / 108 |
| 预测变化样本 | 6555 | 812 |
| 类别翻转 | 389 | 49 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 1204 | 70 → 133 |
| 概率变化样本 | 6897 | 852 |
| 最大概率差的均值 | 0.114527 | 0.113535 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 56.05% |
| 全量 Macro-F1 | 55.10% | 69.55% |

验证集：修复 629 · 退化 58 · 新增误标 75


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1476 | 182 |
| lf_pos_contrast_free_net_positive | 4797 | 681 |
| lf_neg_lukewarm_mediocre | 2731 | 337 |
| lf_neg_friction_cue_stack | 3803 | 460 |
| lf_neg_tail_verdict_balance | 1583 | 195 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 7870dee676e76de9a805ceabaf3c305417bdd74abd145aa5edd3f64a1a76ca5f |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | e46d40768f840e0ed6d54458c2992ee515c19c9cb28dbd8bf260da8e689c0bdb |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | adcb1d746e497dc7aacaa18a339d114016ba4fd289f05b1d6ebda69d14f5fe63 |

</details>
