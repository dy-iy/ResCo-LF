# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10807 | 1566 |
| LF 覆盖 | 5290 → 11240 | 753 → 1622 |
| LF 新增 / 丢失覆盖 | 5950 / 0 | 869 / 0 |
| 聚合输出 | 5290 → 11240 | 753 → 1622 |
| 新增 / 丢失输出 | 5950 / 0 | 869 / 0 |
| 预测变化样本 | 6118 | 893 |
| 类别翻转 | 168 | 24 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 571 | 13 → 82 |
| 概率变化样本 | 10164 | 1472 |
| 最大概率差的均值 | 0.127061 | 0.128817 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.54% | 81.42% |
| 全量 Macro-F1 | 43.46% | 74.24% |

验证集：修复 810 · 退化 7 · 新增误标 83


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommend_or_return | 8 | 3 |
| lf_pos_lexicon_net | 9863 | 1429 |
| lf_neg_lexicon_net | 778 | 117 |
| lf_neg_tired_room | 511 | 68 |
| lf_neg_service_failure | 122 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4041742eec5269a57517113fa0da5097d87c7de4bfd44f7560e4cef717a4029f | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 |
| Snorkel/weak_labels.csv | 7e35546d1ed6ff16698ebd8b06071482c0bde8a01f7184ab264eb70eb7b75ca5 | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c |

</details>
