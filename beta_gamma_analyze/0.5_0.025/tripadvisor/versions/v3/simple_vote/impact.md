# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2499 | 358 |
| LF 覆盖 | 11240 → 10843 | 1622 → 1566 |
| LF 新增 / 丢失覆盖 | 178 / 575 | 33 / 89 |
| 聚合输出 | 10874 → 10422 | 1570 → 1501 |
| 新增 / 丢失输出 | 383 / 835 | 59 / 128 |
| 预测变化样本 | 1333 | 195 |
| 类别翻转 | 115 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 688 | 82 → 104 |
| 概率变化样本 | 1504 | 227 |
| 最大概率差的均值 | 0.056567 | 0.057421 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 78.09% |
| 全量 Macro-F1 | 75.82% | 78.98% |

验证集：修复 51 · 退化 97 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 383 | 50 |
| lf_pos_lexicon_net | 1110 | 167 |
| lf_neg_room_condition_lex | 823 | 101 |
| lf_neg_tail_lex | 343 | 48 |
| lf_neg_negation_signals | 328 | 49 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 6eb3b78928d4b68f0305149715c2c78156d208501c3acdc6bb92108ee526582d |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 5900b57f38f1244cba7932b55318d0ed69c203aee675866d0bf486f776a8a614 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 91aa0470da546640611d4ee99b409255c7b40c42980eecb84ba20fbc79ff2a17 |

</details>
