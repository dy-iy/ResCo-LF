# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 250 | 86 |
| LF 覆盖 | 836 → 859 | 240 → 243 |
| LF 新增 / 丢失覆盖 | 25 / 2 | 5 / 2 |
| 聚合输出 | 836 → 859 | 240 → 243 |
| 新增 / 丢失输出 | 25 / 2 | 5 / 2 |
| 预测变化样本 | 29 | 8 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 18 | 3 → 2 |
| 概率变化样本 | 575 | 155 |
| 最大概率差的均值 | 0.017705 | 0.016739 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.95% | 78.57% |
| 全量 Macro-F1 | 86.92% | 88.23% |

验证集：修复 6 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 9 | 6 |
| lf_professional_trader_service_balance | 199 | 67 |
| lf_peer_debate_lexicon_balance | 45 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 241cfbeeb09d01a898d660dc1ea4ed34c2ce929f68e39d630851b6a453052e64 | 83f9c1092237c03454216a1a54e2760581d3679b5accf342985a77c608691565 |
| results/lf_votes.csv | 178013ede6ce703c0439b0b825c2a069a4bdf528b69a622a02a5e7d0d0668d13 | 58da020506f1d570dcc67ab343b6206f2c6b346df202ba48fede72cdfc8fdbd2 |
| Snorkel/weak_labels.csv | 602d44bac2b2528767542d29347fd77793560c02a8e0435463f250dd854a565d | 7e8a32ba6e69fe011dd1a3f2478395b639e182f04518e34f3f28416afabea292 |

</details>
