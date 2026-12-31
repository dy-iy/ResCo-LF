# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10064 | 1484 |
| LF 覆盖 | 5290 → 10723 | 753 → 1574 |
| LF 新增 / 丢失覆盖 | 5502 / 69 | 827 / 6 |
| 聚合输出 | 5290 → 10723 | 753 → 1574 |
| 新增 / 丢失输出 | 5502 / 69 | 827 / 6 |
| 预测变化样本 | 5868 | 881 |
| 类别翻转 | 297 | 48 |
| 投票未变但聚合预测变化 | 145 | 24 |
| LF 冲突 | 134 → 483 | 13 → 74 |
| 概率变化样本 | 9698 | 1429 |
| 最大概率差的均值 | 0.107369 | 0.110505 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.54% | 81.91% |
| 全量 Macro-F1 | 43.46% | 75.92% |

验证集：修复 821 · 退化 9 · 新增误标 54


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 334 | 44 |
| lf_pos_overall_lexicon | 9232 | 1369 |
| lf_neg_overall_lexicon | 420 | 60 |
| lf_neg_value_service_phrase | 664 | 97 |
| lf_neg_dissatisfied_verdict | 203 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4041742eec5269a57517113fa0da5097d87c7de4bfd44f7560e4cef717a4029f | 94ae5657b5304b8b3a6577ea3ff35d73fee2421befa6a4172683af8c620ea507 |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 7e77eeea85af1001f146e406b92fcf439bdfe21c54c436c761d05cfbbbfaffe8 |
| Snorkel/weak_labels.csv | 7e35546d1ed6ff16698ebd8b06071482c0bde8a01f7184ab264eb70eb7b75ca5 | 3b97b169306eaf4b5a90fdb466204e6cb2b2f7fea3eb639611daabb38f12e90e |

</details>
