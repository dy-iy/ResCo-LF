# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2260 | 280 |
| LF 覆盖 | 4954 → 5671 | 762 → 832 |
| LF 新增 / 丢失覆盖 | 720 / 3 | 71 / 1 |
| 聚合输出 | 4954 → 5671 | 762 → 832 |
| 新增 / 丢失输出 | 720 / 3 | 71 / 1 |
| 预测变化样本 | 736 | 72 |
| 类别翻转 | 13 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 46 | 1 → 0 |
| 概率变化样本 | 3271 | 466 |
| 最大概率差的均值 | 0.003057 | 0.001319 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.32% | 50.69% |
| 全量 Macro-F1 | 51.58% | 53.58% |

验证集：修复 71 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_opinion_netpolarity_lexicon | 1933 | 236 |
| lf_first_person_ownership | 750 | 94 |
| lf_short_product_reaction | 606 | 71 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d383742147c91b4aafcae90f868e2080edefa86e91f7ac25e2b86a4304818a81 | db307aca9b2bfcae2587c5cc275cfc407905c539dc2d5ca955faf3e7c106ffa6 |
| results/lf_votes.csv | ceb03993eec6a5f3577e125e14087adcee199599ecf137f89b89b719fbfbedc9 | d2a79d912338ba44a6016a78020a54ca2d619cfbb6489c6ca559cd3ac58e6174 |
| Snorkel/weak_labels.csv | 59becc7a57aaab45b2014ee3f26841aaf6a5d04f65169a38fc60326185c91867 | 3f10a09261f1d2a6d42b2f02ff18f925e959223ec01760e01428a7462ee90250 |

</details>
