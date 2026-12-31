# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2014 | 302 |
| LF 覆盖 | 10818 → 10927 | 1584 → 1587 |
| LF 新增 / 丢失覆盖 | 319 / 210 | 40 / 37 |
| 聚合输出 | 10428 → 10360 | 1523 → 1497 |
| 新增 / 丢失输出 | 426 / 494 | 53 / 79 |
| 预测变化样本 | 962 | 136 |
| 类别翻转 | 42 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 661 → 957 | 98 → 150 |
| 概率变化样本 | 1119 | 162 |
| 最大概率差的均值 | 0.039797 | 0.039512 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.29% | 77.38% |
| 全量 Macro-F1 | 80.84% | 81.04% |

验证集：修复 31 · 退化 66 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 607 | 93 |
| lf_neg_staff_attitude_lex | 1054 | 149 |
| lf_neg_theft_pattern | 165 | 20 |
| lf_neg_overall_lexnet | 520 | 86 |
| lf_neg_contrast_tail_net | 138 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2939ea9f4c43ad045ba65eea2a2e5db341fcadb1411390118b347e9468420721 | 2f0be343ed6e60df4994485c2889ce57cec7d79b134ba39846f43e13e149b6f1 |
| results/lf_votes.csv | 670618dc63c31f9e3a35cd01fa48267b1b20237b46e1b4a253a73599897943f5 | 40935d0e026d9954001b9153a1dfae4f8477796ebaa5f68de702edb85ccbeb01 |
| simple_vote/weak_labels.csv | 1ebc8b27ebc21c9f87d803d206355876dfe226e534337fdcaa406e9df13672dc | 59dcdaca10e5a71fd05196a60e74cb6516f045841bc0eda42d32ccc7709e4345 |

</details>
