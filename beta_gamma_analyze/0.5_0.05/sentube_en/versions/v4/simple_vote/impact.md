# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 607 | 72 |
| LF 覆盖 | 7496 → 7684 | 1035 → 1053 |
| LF 新增 / 丢失覆盖 | 190 / 2 | 19 / 1 |
| 聚合输出 | 7488 → 7674 | 1034 → 1053 |
| 新增 / 丢失输出 | 192 / 6 | 20 / 1 |
| 预测变化样本 | 198 | 21 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 49 | 3 → 4 |
| 概率变化样本 | 200 | 23 |
| 最大概率差的均值 | 0.008777 | 0.006970 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.48% | 65.73% |
| 全量 Macro-F1 | 84.05% | 85.29% |

验证集：修复 20 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_ownership_device_nonspam | 229 | 31 |
| lf_explanatory_negation_reply | 132 | 16 |
| lf_hypothetical_ownership_question | 121 | 17 |
| lf_comparative_stance_nonspam | 134 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f69d7c2a8ba231dcc09f1e2098f6ae931155df13e2e180b4af9f32bb076639b6 | c090b8f9e28206c6d8658c68034aa8392b9b55e48d9edbf6afb34d992a8d9aa8 |
| results/lf_votes.csv | a360400bfe5f19939faabefc6f21303260ce5d3697bd161b7fc908b08bd540ab | 15b69cee56528b7599ddc49e0fe4e330c4248a7a4c64acd84938cd235e8f4d7c |
| simple_vote/weak_labels.csv | 963d243782050e78d799aa55a2be6e4bfe9d7d2bd5ccdbe462fccd0473a88ac6 | e207f568b80824c24c8b80a13d0721a92b6a788017de343140aaf33cab4fb349 |

</details>
