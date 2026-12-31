# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 12225 | 1524 |
| LF 覆盖 | 10345 → 13585 | 1293 → 1682 |
| LF 新增 / 丢失覆盖 | 3598 / 358 | 447 / 58 |
| 聚合输出 | 10066 → 13310 | 1251 → 1643 |
| 新增 / 丢失输出 | 3783 / 539 | 469 / 77 |
| 预测变化样本 | 4435 | 562 |
| 类别翻转 | 113 | 16 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 645 | 72 → 86 |
| 概率变化样本 | 4579 | 583 |
| 最大概率差的均值 | 0.110951 | 0.113310 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 58.48% |
| 全量 Macro-F1 | 57.56% | 70.41% |

验证集：修复 401 · 退化 30 · 新增误标 84


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 1162 | 150 |
| lf_neg_bal_dismiss | 4372 | 573 |
| lf_pos_bal_impact | 6797 | 786 |
| lf_neg_promise_fail | 2075 | 286 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 25ba6570a6a778816282a214b92097ea858875fab3939753776fc7358f48dfdf |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 4b605b4228bba0490669fb6aa2b247e43e391d8bc5f5d84132cbf8b92243b80c |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 3216508dcb4d4bbbb6112065be60750ab002f7301c9e0037ab08b6e4d2bc79a0 |

</details>
