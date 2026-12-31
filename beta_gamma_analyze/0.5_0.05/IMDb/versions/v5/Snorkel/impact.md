# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10466 | 1299 |
| LF 覆盖 | 14553 → 15495 | 1835 → 1932 |
| LF 新增 / 丢失覆盖 | 1015 / 73 | 107 / 10 |
| 聚合输出 | 14553 → 15495 | 1835 → 1932 |
| 新增 / 丢失输出 | 1015 / 73 | 107 / 10 |
| 预测变化样本 | 1338 | 157 |
| 类别翻转 | 250 | 40 |
| 投票未变但聚合预测变化 | 42 | 6 |
| LF 冲突 | 1338 → 2024 | 160 → 250 |
| 概率变化样本 | 9528 | 1163 |
| 最大概率差的均值 | 0.043747 | 0.044342 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.00% | 67.60% |
| 全量 Macro-F1 | 73.82% | 76.26% |

验证集：修复 113 · 退化 23 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_quality_balance | 698 | 95 |
| lf_neg_dismissive_tone_balance | 4471 | 578 |
| lf_pos_endorsement_balance | 5289 | 645 |
| lf_pos_personal_rating_pattern | 1746 | 183 |
| lf_neg_regret_value_balance | 907 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e794a46e9eea645ef33c8571eec41ac0aa8298489da292f1c8829088aaed953 | 4008a6eaf005b27ffae93adc71406c1a264533750816e883c4e025cfc63a1fab |
| results/lf_votes.csv | c46be36a9d8b1c2514c3ac4a328f7bf435256de32dd13a3acbbbbfedaca3a3d5 | 573f830c4d13a0bb0d7b011fa4f0a3a128836e52e92fbb53f859aeb35c6278c3 |
| Snorkel/weak_labels.csv | e4863aa593d2f1c1a0e778d250b11c2ec69560c2b682e5d5251c9126a33e7bfe | fc738f9db6ccba5c198109b2235f5e8d7959e934fb9467e011099b5f9924dd0b |

</details>
