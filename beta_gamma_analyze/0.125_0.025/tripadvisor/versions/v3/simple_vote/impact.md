# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2024 | 304 |
| LF 覆盖 | 11240 → 11290 | 1622 → 1649 |
| LF 新增 / 丢失覆盖 | 311 / 261 | 56 / 29 |
| 聚合输出 | 10874 → 10798 | 1570 → 1573 |
| 新增 / 丢失输出 | 448 / 524 | 80 / 77 |
| 预测变化样本 | 1081 | 165 |
| 类别翻转 | 109 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 891 | 82 → 142 |
| 概率变化样本 | 1249 | 207 |
| 最大概率差的均值 | 0.046211 | 0.050964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 81.31% |
| 全量 Macro-F1 | 75.82% | 81.21% |

验证集：修复 67 · 退化 54 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 591 | 96 |
| lf_neg_service_value_balance | 601 | 79 |
| lf_neg_late_turn_balance | 601 | 79 |
| lf_neg_expectation_gap_pattern | 594 | 107 |
| lf_neg_room_defect_balance | 520 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | b10be19fd11fd7c6a803ca98677fd2bae5a20ef77c03c0c24b228ad74baec997 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | ef563ea3a7de5fc953abecc6733704fc5d471757ddc200d986c745682e8c09f4 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 1c3cf0ca48deedd07a078e8c5a49c0ef5ddd97622caf6c35927124164f6bf666 |

</details>
