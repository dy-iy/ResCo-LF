# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 469 | 164 |
| LF 覆盖 | 309 → 556 | 96 → 183 |
| LF 新增 / 丢失覆盖 | 247 / 0 | 87 / 0 |
| 聚合输出 | 309 → 554 | 96 → 183 |
| 新增 / 丢失输出 | 245 / 0 | 87 / 0 |
| 预测变化样本 | 245 | 88 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 1 |
| 概率变化样本 | 246 | 89 |
| 最大概率差的均值 | 0.097691 | 0.145563 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 58.12% |
| 全量 Macro-F1 | 45.17% | 73.46% |

验证集：修复 85 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 142 | 55 |
| lf_capital_profit_testimony | 235 | 71 |
| lf_scam_alert_guardrail | 83 | 26 |
| lf_creator_critique_thread | 4 | 6 |
| lf_devotion_endorsement_chain | 40 | 20 |
| lf_independent_risk_discussion | 0 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 0227bfb5a5eb0d0c6c4042f3804933194e1a15ac928735630fd1e0c37488d49c |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 970f663db5e08c24233a92e95187f8dbf4726e9db30cc5d14070edb531537a7a |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 508a9a1132efbec5bd06d4b5be3012699c9d954ae60b37604590a4396eb86cac |

</details>
