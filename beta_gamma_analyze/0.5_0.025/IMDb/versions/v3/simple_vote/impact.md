# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6392 | 838 |
| LF 覆盖 | 10345 → 11331 | 1293 → 1420 |
| LF 新增 / 丢失覆盖 | 1391 / 405 | 186 / 59 |
| 聚合输出 | 10066 → 10950 | 1251 → 1360 |
| 新增 / 丢失输出 | 1501 / 617 | 200 / 91 |
| 预测变化样本 | 2220 | 310 |
| 类别翻转 | 102 | 19 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 647 | 72 → 99 |
| 概率变化样本 | 2354 | 335 |
| 最大概率差的均值 | 0.057028 | 0.065220 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 49.08% |
| 全量 Macro-F1 | 57.56% | 63.42% |

验证集：修复 184 · 退化 48 · 新增误标 35


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 850 | 117 |
| lf_neg_rehash_sequel | 1993 | 303 |
| lf_pos_emotional_payoff | 2968 | 342 |
| lf_neg_expectation_gap | 398 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 24c11ed0854660f31c771b2a8c8e9bd22ba9d48f995559ec5fa91502ee6e7a1b |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | d351bc2f8e3799afb818fb77387de98a2a0af6f5d6e2d579d7bb42a905169a12 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 4fce06a6e3b2d820a3aad1f358cd95466b210e0111d9a3cc1b6601bd73d86a68 |

</details>
