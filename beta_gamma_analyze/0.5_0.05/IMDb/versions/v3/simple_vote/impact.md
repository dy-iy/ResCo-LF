# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10101 | 1270 |
| LF 覆盖 | 10345 → 12919 | 1293 → 1630 |
| LF 新增 / 丢失覆盖 | 2780 / 206 | 365 / 28 |
| 聚合输出 | 10066 → 12504 | 1251 → 1575 |
| 新增 / 丢失输出 | 2903 / 465 | 385 / 61 |
| 预测变化样本 | 3472 | 458 |
| 类别翻转 | 104 | 12 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 971 | 72 → 117 |
| 概率变化样本 | 3811 | 493 |
| 最大概率差的均值 | 0.089981 | 0.093720 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 55.64% |
| 全量 Macro-F1 | 57.56% | 68.16% |

验证集：修复 329 · 退化 29 · 新增误标 68


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 634 | 93 |
| lf_neg_lowquality_balance | 4356 | 554 |
| lf_pos_quality_balance | 5290 | 632 |
| lf_neg_abandon_viewing | 375 | 56 |
| lf_neg_expectation_reversal | 550 | 82 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 2022d04f7e7f35099a3bbe9637b562e1b235539461b3489f58aa661ed3624dc6 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 4c9aca50be6e749c4e6e8d08f72debe71656c2920408ed1ef8e2c1916eb16b0e |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 23d935663ce1b6d40aeb2b3868305f85071450b48663ab9c79d6afdbe5173e33 |

</details>
