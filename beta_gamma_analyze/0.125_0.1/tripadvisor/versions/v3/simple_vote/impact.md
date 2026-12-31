# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2037 | 310 |
| LF 覆盖 | 11240 → 11261 | 1622 → 1638 |
| LF 新增 / 丢失覆盖 | 229 / 208 | 44 / 28 |
| 聚合输出 | 10874 → 10848 | 1570 → 1584 |
| 新增 / 丢失输出 | 385 / 411 | 67 / 53 |
| 预测变化样本 | 917 | 141 |
| 类别翻转 | 121 | 21 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 628 | 82 → 83 |
| 概率变化样本 | 1009 | 157 |
| 最大概率差的均值 | 0.038835 | 0.044189 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 82.02% |
| 全量 Macro-F1 | 75.82% | 82.04% |

验证集：修复 63 · 退化 37 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 331 | 41 |
| lf_positive_recommend_or_return | 207 | 32 |
| lf_pos_lexicon_net | 427 | 68 |
| lf_neg_contrast_lexicon | 1119 | 183 |
| lf_neg_room_sanitation | 579 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | eb41194ae8ea25e43e7d906f5ceed9afd0e65d0b98605dc70d6117f603c606eb |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 2b39d5b41d7b4ee6f84508fbf073e3e7ccf792526da1554322eab79878ab26a5 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 8d706afa454be14c76fa78339a5df95eff75ce355988017f1efa6e1f628b11d5 |

</details>
