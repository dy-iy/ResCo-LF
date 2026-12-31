# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6981 | 904 |
| LF 覆盖 | 12444 → 12686 | 1540 → 1581 |
| LF 新增 / 丢失覆盖 | 648 / 406 | 93 / 52 |
| 聚合输出 | 12444 → 12686 | 1540 → 1581 |
| 新增 / 丢失输出 | 648 / 406 | 93 / 52 |
| 预测变化样本 | 1140 | 158 |
| 类别翻转 | 86 | 13 |
| 投票未变但聚合预测变化 | 4 | 1 |
| LF 冲突 | 711 → 767 | 99 → 102 |
| 概率变化样本 | 9184 | 1139 |
| 最大概率差的均值 | 0.033693 | 0.036009 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.68% | 56.24% |
| 全量 Macro-F1 | 66.41% | 68.89% |

验证集：修复 89 · 退化 25 · 新增误标 17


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
| Snorkel/metrics.json | 0c13673c381662b64efb8018fc22ec42a204dca446bfe5900806756ce262a5eb | 0ed63f2545ff0445548a2ce5dbf8a7d0f91c3a7b1b8f4139ad9c4eeb3d3de399 |
| results/lf_votes.csv | 76c232f6de7d3286dc699d872388b0a0d9e58f5e2afaa956e70ebdf0386c142a | b57e02cbf3e920ef53187421da2517bb070740996bc5dede422e46a7407198ec |
| Snorkel/weak_labels.csv | 8e395f764f99169d0e850de16702a44289e0391ea77161e102798f5e467a155b | 99f855bf4d3c2c598da1e0158614d4146459a84617b6344ffcfd937b430f5886 |

</details>
