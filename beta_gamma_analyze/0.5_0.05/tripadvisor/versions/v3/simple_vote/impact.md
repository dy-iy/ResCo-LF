# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2409 | 358 |
| LF 覆盖 | 11240 → 11314 | 1622 → 1650 |
| LF 新增 / 丢失覆盖 | 286 / 212 | 58 / 30 |
| 聚合输出 | 10874 → 10754 | 1570 → 1571 |
| 新增 / 丢失输出 | 538 / 658 | 92 / 91 |
| 预测变化样本 | 1441 | 220 |
| 类别翻转 | 245 | 37 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 1046 | 82 → 153 |
| 概率变化样本 | 1673 | 258 |
| 最大概率差的均值 | 0.063106 | 0.068761 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 80.44% |
| 全量 Macro-F1 | 75.82% | 81.06% |

验证集：修复 82 · 退化 85 · 新增误标 47


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 784 | 119 |
| lf_neg_service_rude_failure | 943 | 141 |
| lf_neg_negated_praise | 860 | 128 |
| lf_neg_value_standard_complaint | 605 | 102 |
| lf_neg_lexicon_late_weight | 376 | 56 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | e0ce78d62047f2d4af9e73a5ed6a29e8b8ec58ea9697d7d548379fc2149ede7a |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 5e5db7bb6219ce39544f451ea27e34b815352015ec267d4dc1d694b726519115 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | be5181717996b7d5c09a88e7d788184eba1e370af714c40d12ae5d7fba9ac738 |

</details>
