# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 623 | 72 |
| LF 覆盖 | 2546 → 2744 | 278 → 301 |
| LF 新增 / 丢失覆盖 | 198 / 0 | 23 / 0 |
| 聚合输出 | 2546 → 2744 | 278 → 301 |
| 新增 / 丢失输出 | 198 / 0 | 23 / 0 |
| 预测变化样本 | 486 | 55 |
| 类别翻转 | 288 | 32 |
| 投票未变但聚合预测变化 | 263 | 30 |
| LF 冲突 | 25 → 27 | 1 → 1 |
| 概率变化样本 | 898 | 105 |
| 最大概率差的均值 | 0.009370 | 0.011467 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.60% | 59.60% |
| 全量 Macro-F1 | 54.06% | 81.52% |

验证集：修复 55 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_subscription_billing_spam | 50 | 9 |
| lf_slang_fragment_ham | 382 | 41 |
| lf_apology_thanks_ham | 216 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e42342cfc0afa32be3ab52c00491ed2528a41f28ecb9a8e95109b42c3a50d4b6 | 14df0e2e06cc02f2e2511b3107d28df9a230fdcd1525b73f4bddc805c6da53a3 |
| results/lf_votes.csv | f8e39cb89919ef9416fcb5402a41d60a8e4fb980d313e17dbeab9feba7795661 | 98c03de227c5f6d355e1c5491789fe34b79601a4b66b04db7b15024b6889c288 |
| Snorkel/weak_labels.csv | 1bf3f9abd18abe5a5eacc3896bf4da143ab5950063891aed1b04954490b13f66 | 739ce95c4506f3519aa18bb126b5f9323ae7d63637ec2c24e6e92ace2ec7c965 |

</details>
