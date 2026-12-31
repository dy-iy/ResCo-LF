# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 469 | 164 |
| LF 覆盖 | 309 → 556 | 96 → 183 |
| LF 新增 / 丢失覆盖 | 247 / 0 | 87 / 0 |
| 聚合输出 | 309 → 556 | 96 → 183 |
| 新增 / 丢失输出 | 247 / 0 | 87 / 0 |
| 预测变化样本 | 247 | 88 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 1 |
| 概率变化样本 | 433 | 139 |
| 最大概率差的均值 | 0.079059 | 0.108388 |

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
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 977153b795459ccc998b578eeae8a3bdab6e53e2805726076ba0fa41e849243e |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 970f663db5e08c24233a92e95187f8dbf4726e9db30cc5d14070edb531537a7a |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 65dd7eba0e8ef0216977e3e221dfc7f0323e801c677a200f3aff31d4af8fa994 |

</details>
