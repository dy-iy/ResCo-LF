# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6981 | 904 |
| LF 覆盖 | 12444 → 12686 | 1540 → 1581 |
| LF 新增 / 丢失覆盖 | 648 / 406 | 93 / 52 |
| 聚合输出 | 12065 → 12364 | 1485 → 1546 |
| 新增 / 丢失输出 | 829 / 530 | 124 / 63 |
| 预测变化样本 | 1393 | 193 |
| 类别翻转 | 34 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 711 → 767 | 99 → 102 |
| 概率变化样本 | 1679 | 232 |
| 最大概率差的均值 | 0.035840 | 0.039031 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.24% | 55.32% |
| 全量 Macro-F1 | 65.46% | 68.32% |

验证集：修复 104 · 退化 27 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 901 | 116 |
| lf_pos_tail_enjoyment_lex | 2581 | 312 |
| lf_pos_watch_recommendation | 790 | 101 |
| lf_neg_tail_balanced_lex | 2311 | 321 |
| lf_neg_avoid_verdict | 1010 | 134 |
| lf_neg_promise_reversal | 309 | 45 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | adb0ca8527befe2d7b050c8eb2a748e1d4a9f7440fd74f4d192436315008f6c2 | 4e197002d0f0f33a208b3e80d5e5e222f1711edfdd97ec0071446a54af8e522d |
| results/lf_votes.csv | 76c232f6de7d3286dc699d872388b0a0d9e58f5e2afaa956e70ebdf0386c142a | b57e02cbf3e920ef53187421da2517bb070740996bc5dede422e46a7407198ec |
| simple_vote/weak_labels.csv | 683a7fa4acd503c86e2dc879f12406769daf8a1958761ce14b393cde57527ceb | 71bffb99ee19fa463523f86dd970732844842b463e386097b12ab6ae82f8620c |

</details>
