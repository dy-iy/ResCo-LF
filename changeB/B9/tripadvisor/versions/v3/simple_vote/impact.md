# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3708 | 548 |
| LF 覆盖 | 11240 → 11023 | 1622 → 1614 |
| LF 新增 / 丢失覆盖 | 239 / 456 | 51 / 59 |
| 聚合输出 | 10874 → 10475 | 1570 → 1529 |
| 新增 / 丢失输出 | 430 / 829 | 76 / 117 |
| 预测变化样本 | 1439 | 213 |
| 类别翻转 | 180 | 20 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 827 | 82 → 126 |
| 概率变化样本 | 1587 | 241 |
| 最大概率差的均值 | 0.061212 | 0.062891 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 79.45% |
| 全量 Macro-F1 | 75.82% | 80.80% |

验证集：修复 71 · 退化 92 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 216 | 27 |
| lf_positive_recommend_or_return | 1549 | 229 |
| lf_pos_lexicon_net | 890 | 135 |
| lf_neg_service_attitude | 670 | 98 |
| lf_neg_value_mismatch | 261 | 49 |
| lf_neg_room_condition_net | 684 | 104 |
| lf_neg_lex_net_contrast | 186 | 43 |
| lf_neg_conclusion_verdict | 232 | 30 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 130d0309b5c1489e5c39d5737020d189b55dc7c6ab45c9ed150b8e471cb4f266 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | e5b3c9428b9202891a2dad52594f41dee2857343707c9d19b8d14535b128c398 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | a0bf2eaafe06f3f51dd54f22bda41a346e3da9f78954208dae8cb21587750cc1 |

</details>
