# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2418 | 351 |
| LF 覆盖 | 11240 → 10818 | 1622 → 1584 |
| LF 新增 / 丢失覆盖 | 164 / 586 | 35 / 73 |
| 聚合输出 | 10874 → 10428 | 1570 → 1523 |
| 新增 / 丢失输出 | 381 / 827 | 64 / 111 |
| 预测变化样本 | 1358 | 191 |
| 类别翻转 | 150 | 16 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 661 | 82 → 98 |
| 概率变化样本 | 1509 | 220 |
| 最大概率差的均值 | 0.058631 | 0.058515 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 79.29% |
| 全量 Macro-F1 | 75.82% | 80.84% |

验证集：修复 63 · 退化 87 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommend_or_return | 103 | 16 |
| lf_pos_lexicon_net | 1277 | 185 |
| lf_neg_lexicon_tail | 424 | 82 |
| lf_neg_hygiene_quality | 797 | 111 |
| lf_neg_value_expectation | 466 | 67 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 2939ea9f4c43ad045ba65eea2a2e5db341fcadb1411390118b347e9468420721 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 670618dc63c31f9e3a35cd01fa48267b1b20237b46e1b4a253a73599897943f5 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 1ebc8b27ebc21c9f87d803d206355876dfe226e534337fdcaa406e9df13672dc |

</details>
