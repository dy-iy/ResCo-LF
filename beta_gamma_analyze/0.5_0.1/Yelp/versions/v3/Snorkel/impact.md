# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12098 | 1556 |
| LF 覆盖 | 13941 → 18250 | 1783 → 2353 |
| LF 新增 / 丢失覆盖 | 4867 / 558 | 623 / 53 |
| 聚合输出 | 13941 → 18250 | 1783 → 2353 |
| 新增 / 丢失输出 | 4867 / 558 | 623 / 53 |
| 预测变化样本 | 6247 | 779 |
| 类别翻转 | 822 | 103 |
| 投票未变但聚合预测变化 | 47 | 6 |
| LF 冲突 | 574 → 1204 | 70 → 133 |
| 概率变化样本 | 17320 | 2161 |
| 最大概率差的均值 | 0.121283 | 0.119869 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 56.63% |
| 全量 Macro-F1 | 55.40% | 69.60% |

验证集：修复 634 · 退化 59 · 新增误标 92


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
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 0870745b1627d072bc213f54751fc9beb5f81370002b7b611c5bffb46e2fa92e |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | e46d40768f840e0ed6d54458c2992ee515c19c9cb28dbd8bf260da8e689c0bdb |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | 7f284b53910df1962fc02b4456f23f066b96ae5bac91ea16b38d82f8a1e538b5 |

</details>
