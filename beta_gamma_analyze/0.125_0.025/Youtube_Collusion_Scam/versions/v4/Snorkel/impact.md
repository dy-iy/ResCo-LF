# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 209 | 76 |
| LF 覆盖 | 671 → 712 | 232 → 240 |
| LF 新增 / 丢失覆盖 | 52 / 11 | 11 / 3 |
| 聚合输出 | 671 → 712 | 232 → 240 |
| 新增 / 丢失输出 | 52 / 11 | 11 / 3 |
| 预测变化样本 | 63 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 8 | 9 → 5 |
| 概率变化样本 | 438 | 155 |
| 最大概率差的均值 | 0.037233 | 0.046155 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.35% | 77.60% |
| 全量 Macro-F1 | 85.15% | 87.35% |

验证集：修复 11 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_discussion_banter_lexicon | 47 | 15 |
| lf_multi_speaker_ticker_dialogue | 129 | 50 |
| lf_creator_analysis_echo | 2 | 2 |
| lf_skeptic_hype_balance | 15 | 6 |
| lf_coin_allocation_chatter | 84 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ffd40266f00e7b0deab44346ca0fda02c184ad63f4950bd6b63dcc057f06e484 | 103b43c365e1ba572dbcbfb36712edd428f6760eab9d75c4400bec9224a3269c |
| results/lf_votes.csv | d1c82d26ff2ba34148cbad09f29cf58344c808d9f8c7fd656500d28587802c93 | d41aa89b2fd129b4ceb259a7174b27603345e18cd3a253eb16b529dc860111aa |
| Snorkel/weak_labels.csv | 99a5d6aa0a4edf5e19ea4f4db0e23c0151197608b1d57b6e6aa384f8e3c75c4d | ad168340ea41b04bd0e36e8c45a44fb31ef039977f5d2d6c24ac410ede020fb2 |

</details>
