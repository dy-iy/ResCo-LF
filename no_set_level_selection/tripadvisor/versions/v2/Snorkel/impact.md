# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10458 | 1521 |
| LF 覆盖 | 5290 → 10886 | 753 → 1586 |
| LF 新增 / 丢失覆盖 | 5596 / 0 | 833 / 0 |
| 聚合输出 | 5290 → 10886 | 753 → 1586 |
| 新增 / 丢失输出 | 5596 / 0 | 833 / 0 |
| 预测变化样本 | 5841 | 866 |
| 类别翻转 | 245 | 33 |
| 投票未变但聚合预测变化 | 83 | 18 |
| LF 冲突 | 134 → 620 | 13 → 95 |
| 概率变化样本 | 9807 | 1435 |
| 最大概率差的均值 | 0.114147 | 0.115984 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.54% | 81.80% |
| 全量 Macro-F1 | 43.46% | 75.06% |

验证集：修复 815 · 退化 5 · 新增误标 51


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance_net | 9051 | 1345 |
| lf_pos_aspect_praise | 6140 | 903 |
| lf_neg_lexicon_balance_net | 502 | 73 |
| lf_neg_facility_failure_pattern | 678 | 95 |
| lf_neg_verdict_severe | 342 | 49 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4041742eec5269a57517113fa0da5097d87c7de4bfd44f7560e4cef717a4029f | bfc6c6d9905cc6842c5a756bb8e3f00264a138afa1be4f1a548c469b985b0c57 |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 34c14995751a37a275d1bfdb1dc329e356229143667c8eacab1db00921226bb6 |
| Snorkel/weak_labels.csv | 7e35546d1ed6ff16698ebd8b06071482c0bde8a01f7184ab264eb70eb7b75ca5 | b86b1cc5d32f62df9808c5e3044d9d6ac90342e46216dd45b829daf3b81322b5 |

</details>
