# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2360 | 314 |
| LF 覆盖 | 2237 → 3769 | 352 → 565 |
| LF 新增 / 丢失覆盖 | 1535 / 3 | 214 / 1 |
| 聚合输出 | 2232 → 3761 | 350 → 563 |
| 新增 / 丢失输出 | 1536 / 7 | 215 / 2 |
| 预测变化样本 | 1544 | 217 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 12 | 3 → 3 |
| 概率变化样本 | 1579 | 219 |
| 最大概率差的均值 | 0.069108 | 0.068144 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.79% | 35.08% |
| 全量 Macro-F1 | 61.13% | 69.52% |

验证集：修复 215 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_review_feedback | 38 | 3 |
| lf_informal_banter_laugh | 1404 | 237 |
| lf_opinion_sentiment_net | 1045 | 94 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c35b77e31c259ff1cdce4185ca107d76ced9cfabb5f5b6d8a15cae04b88bfbfe | 8e4eb55c49c3ce3f1cc7dcbdaa3ec101367afc69e4d29b3aab5e8b22ce454c1e |
| results/lf_votes.csv | 5a93399f6793c0aaed1a8097d2569959f9b65ca186e8e7ac847ed2fb2de7c655 | c4f1ea06d58d873cf23f432ddbc2a34a0ce44aa5a3b17c2c45e1f9633b9e631a |
| simple_vote/weak_labels.csv | 9129e4309f08e8d4c7e30baadc0621b0598698601b704226d64299ea429f89bc | 25748e4d29407bfa595aa9c36e2f8886acd97bcab5553401ed974c4379ea1640 |

</details>
