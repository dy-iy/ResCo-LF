# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 254 | 96 |
| LF 覆盖 | 712 → 772 | 240 → 256 |
| LF 新增 / 丢失覆盖 | 60 / 0 | 16 / 0 |
| 聚合输出 | 712 → 772 | 240 → 256 |
| 新增 / 丢失输出 | 60 / 0 | 16 / 0 |
| 预测变化样本 | 61 | 16 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 8 → 11 | 5 → 5 |
| 概率变化样本 | 531 | 177 |
| 最大概率差的均值 | 0.034258 | 0.037511 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.60% | 82.47% |
| 全量 Macro-F1 | 87.35% | 90.14% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_coin_technical_discussion_balance | 171 | 68 |
| lf_income_claim_guidance_balance | 69 | 24 |
| lf_obfuscated_contact_guide_chain | 23 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 103b43c365e1ba572dbcbfb36712edd428f6760eab9d75c4400bec9224a3269c | 76e1f0878d1023120461ff1365dd41341ac8be58be12e649fdb209f66bbb696f |
| results/lf_votes.csv | d41aa89b2fd129b4ceb259a7174b27603345e18cd3a253eb16b529dc860111aa | 18d261f77ed231209f38f30f335e9dddb1877192e339f29518001bfa3b116347 |
| Snorkel/weak_labels.csv | ad168340ea41b04bd0e36e8c45a44fb31ef039977f5d2d6c24ac410ede020fb2 | 2fd940f041508ec4f9060d46d7c74b86623d4cb022cdcd0213a8aba091e4d059 |

</details>
