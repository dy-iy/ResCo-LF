# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5143 | 633 |
| LF 覆盖 | 14197 → 14734 | 1740 → 1812 |
| LF 新增 / 丢失覆盖 | 537 / 0 | 72 / 0 |
| 聚合输出 | 13842 → 14324 | 1701 → 1770 |
| 新增 / 丢失输出 | 621 / 139 | 83 / 14 |
| 预测变化样本 | 763 | 100 |
| 类别翻转 | 3 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 917 → 1176 | 102 → 125 |
| 概率变化样本 | 1075 | 132 |
| 最大概率差的均值 | 0.019427 | 0.019526 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.44% | 62.76% |
| 全量 Macro-F1 | 71.84% | 73.44% |

验证集：修复 66 · 退化 8 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_pacing_plot_lex | 1395 | 207 |
| lf_pos_watch_recommend_lex | 2356 | 278 |
| lf_neg_craft_disappoint_lex | 751 | 78 |
| lf_pos_performance_praise_lex | 513 | 67 |
| lf_neg_warning_imperative | 739 | 83 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f2608781bd8eea1849353002e11cfd549cdc7bee020f45e92bdd4e0b5f3e1d15 | d0a32b35e55566276bdbaeedd97e6ed9926e53fb987cb027862ae407faf63454 |
| results/lf_votes.csv | 350123c5727cd57b7aaefd376b5074312bce7320708068ad7b2daacad56e5627 | 66b311959a46684506a961d9faf8e1eec563ab66178175ff789f408dfd89f44c |
| simple_vote/weak_labels.csv | deb15ab04898ee7b097e58e2ac995db30d4468284b1b28cf061efd63637fcb69 | c4bab5be2fe865ca564a45b666d3f87c7c2014065b0460042350ed594259028b |

</details>
