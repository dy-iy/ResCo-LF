# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1741 | 246 |
| LF 覆盖 | 10886 → 11083 | 1586 → 1621 |
| LF 新增 / 丢失覆盖 | 227 / 30 | 38 / 3 |
| 聚合输出 | 10886 → 11083 | 1586 → 1621 |
| 新增 / 丢失输出 | 227 / 30 | 38 / 3 |
| 预测变化样本 | 380 | 61 |
| 类别翻转 | 123 | 20 |
| 投票未变但聚合预测变化 | 19 | 2 |
| LF 冲突 | 620 → 856 | 95 → 130 |
| 概率变化样本 | 3907 | 573 |
| 最大概率差的均值 | 0.028484 | 0.030782 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.80% | 83.99% |
| 全量 Macro-F1 | 75.06% | 80.86% |

验证集：修复 46 · 退化 6 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 621 | 85 |
| lf_neg_lex_contrast_net | 599 | 90 |
| lf_neg_service_attitude_pattern | 549 | 68 |
| lf_neg_value_disappoint_lex | 294 | 50 |
| lf_neg_hygiene_wear_lex | 294 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfc6c6d9905cc6842c5a756bb8e3f00264a138afa1be4f1a548c469b985b0c57 | 7c6364bc3914d51da14074abb96eac201debd82dec4163602859ab4e59c60a50 |
| results/lf_votes.csv | 34c14995751a37a275d1bfdb1dc329e356229143667c8eacab1db00921226bb6 | 675472fa90ae0858e1bcce301c873d20fb99ed40429af12e674066c002100582 |
| Snorkel/weak_labels.csv | b86b1cc5d32f62df9808c5e3044d9d6ac90342e46216dd45b829daf3b81322b5 | 9604586ff0a9b3240b7afd8ebb8deb0ec6bd4d9a36a90fd211918a4c6fcf7933 |

</details>
