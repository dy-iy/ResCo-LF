# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7027 | 892 |
| LF 覆盖 | 13585 → 14197 | 1682 → 1740 |
| LF 新增 / 丢失覆盖 | 642 / 30 | 63 / 5 |
| 聚合输出 | 13585 → 14197 | 1682 → 1740 |
| 新增 / 丢失输出 | 642 / 30 | 63 / 5 |
| 预测变化样本 | 789 | 82 |
| 类别翻转 | 117 | 14 |
| 投票未变但聚合预测变化 | 22 | 6 |
| LF 冲突 | 645 → 917 | 86 → 102 |
| 概率变化样本 | 10048 | 1179 |
| 最大概率差的均值 | 0.023643 | 0.020250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.64% | 61.64% |
| 全量 Macro-F1 | 71.20% | 72.64% |

验证集：修复 57 · 退化 7 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_verdict_phrase | 280 | 33 |
| lf_neg_sentiment_lexicon | 3123 | 412 |
| lf_neg_overrated_didnt_enjoy | 948 | 107 |
| lf_pos_craft_praise_pattern | 750 | 88 |
| lf_pos_entertainment_lexicon | 2782 | 355 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f556359d517c9f72e5b8250d53acbf5c48e594a174d5642f278e0a6399b28914 | 673974bffe05659c571364dc08e10e81bcbc838e2671304fc4d71b2b27163b56 |
| results/lf_votes.csv | 4b605b4228bba0490669fb6aa2b247e43e391d8bc5f5d84132cbf8b92243b80c | 350123c5727cd57b7aaefd376b5074312bce7320708068ad7b2daacad56e5627 |
| Snorkel/weak_labels.csv | 94ae629bb2ab35be0cbced91e1698e9876e79c88966b1c12e38f854b9ed01fc2 | 287c825b0b8a195803a6fdecf4980cd36d054cc6b702e3170639891550e5d60f |

</details>
