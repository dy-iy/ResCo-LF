# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5143 | 633 |
| LF 覆盖 | 14197 → 14734 | 1740 → 1812 |
| LF 新增 / 丢失覆盖 | 537 / 0 | 72 / 0 |
| 聚合输出 | 14197 → 14734 | 1740 → 1812 |
| 新增 / 丢失输出 | 537 / 0 | 72 / 0 |
| 预测变化样本 | 694 | 95 |
| 类别翻转 | 157 | 23 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 917 → 1176 | 102 → 125 |
| 概率变化样本 | 9876 | 1160 |
| 最大概率差的均值 | 0.023507 | 0.024890 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.64% | 63.92% |
| 全量 Macro-F1 | 72.64% | 74.10% |

验证集：修复 68 · 退化 11 · 新增误标 27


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
| Snorkel/metrics.json | 673974bffe05659c571364dc08e10e81bcbc838e2671304fc4d71b2b27163b56 | 9edd9be3baf84c83637ae0bffc8cc6a12275f90b12bd1fe19e594f502e669a6f |
| results/lf_votes.csv | 350123c5727cd57b7aaefd376b5074312bce7320708068ad7b2daacad56e5627 | 66b311959a46684506a961d9faf8e1eec563ab66178175ff789f408dfd89f44c |
| Snorkel/weak_labels.csv | 287c825b0b8a195803a6fdecf4980cd36d054cc6b702e3170639891550e5d60f | e331e9702487fe945ca1002e2c56457f27b3a66796babb6d346db7207d23d23a |

</details>
