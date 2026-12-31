# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1938 | 288 |
| LF 覆盖 | 10927 → 10973 | 1587 → 1594 |
| LF 新增 / 丢失覆盖 | 179 / 133 | 31 / 24 |
| 聚合输出 | 10360 → 10343 | 1497 → 1505 |
| 新增 / 丢失输出 | 349 / 366 | 65 / 57 |
| 预测变化样本 | 752 | 128 |
| 类别翻转 | 37 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 957 → 1150 | 150 → 164 |
| 概率变化样本 | 974 | 159 |
| 最大概率差的均值 | 0.031000 | 0.035278 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.38% | 76.61% |
| 全量 Macro-F1 | 81.04% | 80.88% |

验证集：修复 35 · 退化 49 · 新增误标 36


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 299 | 48 |
| lf_neg_staff_attitude_lex | 129 | 26 |
| lf_neg_theft_pattern | 46 | 8 |
| lf_neg_booking_dispute_struct | 615 | 90 |
| lf_neg_room_value_ledger | 1117 | 155 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2f0be343ed6e60df4994485c2889ce57cec7d79b134ba39846f43e13e149b6f1 | d079053669c14f97b8a9a8aa9c66cd7ce961963e93129a31cbd0d667ced4f61f |
| results/lf_votes.csv | 40935d0e026d9954001b9153a1dfae4f8477796ebaa5f68de702edb85ccbeb01 | ebdc5c2044bc651fa2a08ad690ea3a30b6f97be851a62188895a60acbf1406dc |
| simple_vote/weak_labels.csv | 59dcdaca10e5a71fd05196a60e74cb6516f045841bc0eda42d32ccc7709e4345 | 1b0256fcbbe1b501ce442e8d0600e48c5e3bbf6b8fda0bbdbcde67a8cd3f997a |

</details>
