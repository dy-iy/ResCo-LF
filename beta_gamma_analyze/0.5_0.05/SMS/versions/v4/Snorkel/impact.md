# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 735 | 94 |
| LF 覆盖 | 2345 → 2575 | 273 → 308 |
| LF 新增 / 丢失覆盖 | 230 / 0 | 35 / 0 |
| 聚合输出 | 2345 → 2575 | 273 → 308 |
| 新增 / 丢失输出 | 230 / 0 | 35 / 0 |
| 预测变化样本 | 234 | 35 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 32 | 1 → 1 |
| 概率变化样本 | 1976 | 245 |
| 最大概率差的均值 | 0.008803 | 0.011053 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.00% | 54.40% |
| 全量 Macro-F1 | 59.26% | 62.18% |

验证集：修复 32 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_adult_premium_spam | 18 | 4 |
| lf_casual_negation_ham | 314 | 37 |
| lf_ya_short_affirm_ham | 257 | 38 |
| lf_personal_emotion_ham | 200 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9ba9746fb6ec0206d98d3f1e55e3c3468a721c4c453be69936fe0096b3b0cf62 | 08c8496651234c8b8b18f22369dd6be8bf7efa8de11fd42ea4e5c228ce995814 |
| results/lf_votes.csv | 691c63c13ceb4eb662f338ccd7e99e92d283e2d25e53872c5638ac063bb24fa0 | a1e57a72402274e423eb30f22c4e1ccfe6424af38dc3b995d5108330cf83d473 |
| Snorkel/weak_labels.csv | 24db9ed52f8e004bd5caf03447a0318588aff41d9ba841aa8a18eaa3ff43a87b | 6496b97216e11378e0a9c83a039982a988e884f86c7a4eab1224f842a1ab04a3 |

</details>
