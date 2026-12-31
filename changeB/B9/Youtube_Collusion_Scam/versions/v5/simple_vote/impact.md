# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 180 | 67 |
| LF 覆盖 | 688 → 718 | 220 → 240 |
| LF 新增 / 丢失覆盖 | 30 / 0 | 20 / 0 |
| 聚合输出 | 687 → 714 | 218 → 237 |
| 新增 / 丢失输出 | 30 / 3 | 20 / 1 |
| 预测变化样本 | 33 | 21 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 11 | 2 → 3 |
| 概率变化样本 | 36 | 21 |
| 最大概率差的均值 | 0.013628 | 0.034091 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.45% | 75.97% |
| 全量 Macro-F1 | 82.97% | 86.32% |

验证集：修复 18 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_news_event_gossip_without_pitch | 36 | 16 |
| lf_clickbait_channel_dissent | 11 | 13 |
| lf_private_referral_recovery_pitch | 79 | 18 |
| lf_staking_hold_market_discussion | 68 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0c12cbea1055d395d760df9ccfd44b2117f35bc60ffcdbbfdad6aad480f7aefa | 194a8edeed88b7654f09aca6d72f0654d5bcde5cdbc6239efc0d4f33a4ca5e5c |
| results/lf_votes.csv | fa96451638ff4e55641c030bc061b0244b965923049c2f7b6fa7c04d7b0d4301 | 44453796cc554620b711c7c3f95d4fd8e1e0dc72a974d93b54e2650769fa8d0d |
| simple_vote/weak_labels.csv | d7dc754329cadd4fb6ded9b95e8bdfe165891fb6d9b4b4f8c65ff8a27c73d11d | 0185d8170ed3df5954ac738b9488a161e0b069cf0e3a5308a664543179f7afdd |

</details>
