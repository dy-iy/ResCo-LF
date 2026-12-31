# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 554 | 192 |
| LF 覆盖 | 642 → 758 | 212 → 241 |
| LF 新增 / 丢失覆盖 | 122 / 6 | 35 / 6 |
| 聚合输出 | 642 → 758 | 212 → 241 |
| 新增 / 丢失输出 | 122 / 6 | 35 / 6 |
| 预测变化样本 | 148 | 44 |
| 类别翻转 | 20 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 19 | 9 → 4 |
| 概率变化样本 | 534 | 170 |
| 最大概率差的均值 | 0.072160 | 0.082996 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.91% | 77.60% |
| 全量 Macro-F1 | 78.73% | 87.54% |

验证集：修复 38 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 41 | 18 |
| lf_new_debate_no_promo | 52 | 28 |
| lf_one_lex_testimonial_ledger | 323 | 85 |
| lf_zero_lex_chat_no_pitch | 211 | 99 |
| lf_one_struct_dm_channel_handle | 13 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 698c11cb3eb45ba5a514e0c8b2e26c6b1d7b2e394fc3eea1fa77007b85f143e5 | e58cfcaa1b7b1e0326235c0f2568351183fee1a7af28568db53697196c8eb302 |
| results/lf_votes.csv | e3af2ee24abfdaf8c76911c295a769f53a5b305e5b32a01e682ab7724c9d82c7 | dd3c1929661370f5db526357e3e24a2072f5e9987152b88255d30ddd490879d3 |
| Snorkel/weak_labels.csv | 0082c367b5b09dfb1af8934ae2525bb5de44edb169855c5a5e4bb602918ee0d3 | bab4f9baffc4eea33007d3ce7accb4aa83e74f0640f90975c58036fe7a04af8d |

</details>
