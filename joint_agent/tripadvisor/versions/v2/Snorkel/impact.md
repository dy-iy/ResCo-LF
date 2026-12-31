# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 8594 | 1290 |
| LF 覆盖 | 5290 → 9918 | 753 → 1458 |
| LF 新增 / 丢失覆盖 | 4656 / 28 | 708 / 3 |
| 聚合输出 | 5290 → 9918 | 753 → 1458 |
| 新增 / 丢失输出 | 4656 / 28 | 708 / 3 |
| 预测变化样本 | 5059 | 770 |
| 类别翻转 | 375 | 59 |
| 投票未变但聚合预测变化 | 69 | 12 |
| LF 冲突 | 134 → 810 | 13 → 111 |
| 概率变化样本 | 8814 | 1302 |
| 最大概率差的均值 | 0.110906 | 0.111406 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.54% | 75.36% |
| 全量 Macro-F1 | 43.46% | 77.14% |

验证集：修复 706 · 退化 14 · 新增误标 61


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 223 | 30 |
| lf_positive_tail_balance | 7420 | 1130 |
| lf_negative_net_sentiment | 779 | 109 |
| lf_negative_service_value | 919 | 132 |
| lf_negative_facility_issue | 699 | 98 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4041742eec5269a57517113fa0da5097d87c7de4bfd44f7560e4cef717a4029f | d4343fc2b4f9374df7a6136ad700c95dbf2f6251196c1d3e3bd2834b996eb21e |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 61ddc05111fcbab624d5dbf22f5bc9e942a34f841c2925f204057104ed98397c |
| Snorkel/weak_labels.csv | 7e35546d1ed6ff16698ebd8b06071482c0bde8a01f7184ab264eb70eb7b75ca5 | c10cdcec3667ba605bd12ad41568bb7d25c64daa1f2254900e4138385dbfb036 |

</details>
