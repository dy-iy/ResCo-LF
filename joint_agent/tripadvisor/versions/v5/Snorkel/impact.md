# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7941 | 1164 |
| LF 覆盖 | 10932 → 11282 | 1601 → 1652 |
| LF 新增 / 丢失覆盖 | 405 / 55 | 57 / 6 |
| 聚合输出 | 10932 → 11282 | 1601 → 1652 |
| 新增 / 丢失输出 | 405 / 55 | 57 / 6 |
| 预测变化样本 | 809 | 119 |
| 类别翻转 | 349 | 56 |
| 投票未变但聚合预测变化 | 48 | 9 |
| LF 冲突 | 1567 → 2291 | 231 → 337 |
| 概率变化样本 | 5539 | 826 |
| 最大概率差的均值 | 0.041786 | 0.045597 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.53% | 83.61% |
| 全量 Macro-F1 | 81.58% | 81.52% |

验证集：修复 70 · 退化 32 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_tail_balance | 607 | 94 |
| lf_neg_contrast_lexicon_balance | 638 | 98 |
| lf_neg_room_deterioration_noise | 1762 | 259 |
| lf_neg_reservation_failure_evidence | 260 | 37 |
| lf_pos_location_comfort_tail_v2 | 6152 | 906 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3692d647ae477d9a009c7b68978329bbb9825c41712f2ae4f97b1ab956cf90f5 | 0a498f6dfbc93d9db96f97211f9f3ad1b57ea87fc7a2ee35cdee0632720111c9 |
| results/lf_votes.csv | 0ec5dde20173a3a7253be052bc886918f2f332bd86f6d22bd651bfebf34fb99f | ac7be1a84e055c13587c4cdfd07eb265e19ab0938b5578e2cacd590c93607e6d |
| Snorkel/weak_labels.csv | 24d6892e02848d6ce32f16cc0fe70891339b55d7c3c05baa0b9d66878e840bc2 | caeb8e519fafccc01c092e8d9e405320d1b20c923ecf72da01013244b7159ebe |

</details>
