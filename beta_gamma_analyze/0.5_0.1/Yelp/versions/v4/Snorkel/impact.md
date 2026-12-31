# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14978 | 1986 |
| LF 覆盖 | 18250 → 22279 | 2353 → 2856 |
| LF 新增 / 丢失覆盖 | 4029 / 0 | 503 / 0 |
| 聚合输出 | 18250 → 22279 | 2353 → 2856 |
| 新增 / 丢失输出 | 4029 / 0 | 503 / 0 |
| 预测变化样本 | 4772 | 582 |
| 类别翻转 | 743 | 79 |
| 投票未变但聚合预测变化 | 110 | 16 |
| LF 冲突 | 1204 → 2292 | 133 → 267 |
| 概率变化样本 | 18894 | 2356 |
| 最大概率差的均值 | 0.098257 | 0.096601 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.63% | 65.29% |
| 全量 Macro-F1 | 69.60% | 73.19% |

验证集：修复 373 · 退化 44 · 新增误标 209


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_mild_caveat_net | 13653 | 1799 |
| lf_neg_wanted_to_like_disappointed | 1070 | 166 |
| lf_neg_value_money_complaint | 124 | 17 |
| lf_pos_dismiss_negative_reviews | 388 | 48 |
| lf_neg_decline_and_lukewarm_tail | 118 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0870745b1627d072bc213f54751fc9beb5f81370002b7b611c5bffb46e2fa92e | 40adb6746f7962878a7a1ee6dc5c0732b710c727e90e5b28552394c9c81798bd |
| results/lf_votes.csv | e46d40768f840e0ed6d54458c2992ee515c19c9cb28dbd8bf260da8e689c0bdb | 581353ef45d8196ca55c5d4570b983ce1a79339afef7375c6f089486a7cc395c |
| Snorkel/weak_labels.csv | 7f284b53910df1962fc02b4456f23f066b96ae5bac91ea16b38d82f8a1e538b5 | 34459bccc6ec920e93b609c7db4416cc451de3b6ec2a17d1e74c8a82512169bc |

</details>
