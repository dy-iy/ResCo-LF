# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7027 | 892 |
| LF 覆盖 | 13585 → 14197 | 1682 → 1740 |
| LF 新增 / 丢失覆盖 | 642 / 30 | 63 / 5 |
| 聚合输出 | 13310 → 13842 | 1643 → 1701 |
| 新增 / 丢失输出 | 725 / 193 | 75 / 17 |
| 预测变化样本 | 928 | 92 |
| 类别翻转 | 10 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 645 → 917 | 86 → 102 |
| 概率变化样本 | 1392 | 143 |
| 最大概率差的均值 | 0.026879 | 0.020361 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.48% | 60.44% |
| 全量 Macro-F1 | 70.41% | 71.84% |

验证集：修复 58 · 退化 9 · 新增误标 17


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
| simple_vote/metrics.json | 25ba6570a6a778816282a214b92097ea858875fab3939753776fc7358f48dfdf | f2608781bd8eea1849353002e11cfd549cdc7bee020f45e92bdd4e0b5f3e1d15 |
| results/lf_votes.csv | 4b605b4228bba0490669fb6aa2b247e43e391d8bc5f5d84132cbf8b92243b80c | 350123c5727cd57b7aaefd376b5074312bce7320708068ad7b2daacad56e5627 |
| simple_vote/weak_labels.csv | 3216508dcb4d4bbbb6112065be60750ab002f7301c9e0037ab08b6e4d2bc79a0 | deb15ab04898ee7b097e58e2ac995db30d4468284b1b28cf061efd63637fcb69 |

</details>
