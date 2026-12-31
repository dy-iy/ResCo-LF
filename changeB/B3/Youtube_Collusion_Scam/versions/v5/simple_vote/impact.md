# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 250 | 86 |
| LF 覆盖 | 836 → 859 | 240 → 243 |
| LF 新增 / 丢失覆盖 | 25 / 2 | 5 / 2 |
| 聚合输出 | 824 → 848 | 237 → 242 |
| 新增 / 丢失输出 | 29 / 5 | 8 / 3 |
| 预测变化样本 | 34 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 18 | 3 → 2 |
| 概率变化样本 | 39 | 11 |
| 最大概率差的均值 | 0.013535 | 0.016775 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.97% | 78.25% |
| 全量 Macro-F1 | 86.26% | 88.02% |

验证集：修复 8 · 退化 1 · 新增误标 0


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
| simple_vote/metrics.json | fe707ee1ab42c51484bee6d68a6fc3e43ae8c5c7469050546665fa99e6cbd21d | bfe26ded5d6056d3c074e21e1186be75469354049dfb18f00360a9d26a67b3e7 |
| results/lf_votes.csv | 178013ede6ce703c0439b0b825c2a069a4bdf528b69a622a02a5e7d0d0668d13 | 58da020506f1d570dcc67ab343b6206f2c6b346df202ba48fede72cdfc8fdbd2 |
| simple_vote/weak_labels.csv | c3b3a4312f0be46e251e0096ed2915e66fbadf77ee3653313f2374027ed8fdfa | e8c86acbf231f7f66678ea29c5829b3f4864a216de4e9d491077e7835d52ba05 |

</details>
