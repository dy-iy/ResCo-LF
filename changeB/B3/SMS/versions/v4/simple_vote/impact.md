# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 623 | 72 |
| LF 覆盖 | 2546 → 2744 | 278 → 301 |
| LF 新增 / 丢失覆盖 | 198 / 0 | 23 / 0 |
| 聚合输出 | 2531 → 2729 | 278 → 301 |
| 新增 / 丢失输出 | 198 / 0 | 23 / 0 |
| 预测变化样本 | 198 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 27 | 1 → 1 |
| 概率变化样本 | 200 | 23 |
| 最大概率差的均值 | 0.021786 | 0.023000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.00% | 59.60% |
| 全量 Macro-F1 | 77.41% | 81.52% |

验证集：修复 23 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 3e1a5397463e1cf8b019713cf0f1a5d0be84730efe771f6a6a59bd5606507152 | ac960fb5130fd0fac21ca214b919092097b2a715476b8b043fb58b3d6ee2534c |
| results/lf_votes.csv | f8e39cb89919ef9416fcb5402a41d60a8e4fb980d313e17dbeab9feba7795661 | 98c03de227c5f6d355e1c5491789fe34b79601a4b66b04db7b15024b6889c288 |
| simple_vote/weak_labels.csv | 2569928121a49dbbaa1c7ac5c93047871c6a0692e4cbe0babdcca00681062b8b | 7fb16fc1ccd8bab08881b10d1fa843913c11d959f587f577312bd68c45501f1f |

</details>
