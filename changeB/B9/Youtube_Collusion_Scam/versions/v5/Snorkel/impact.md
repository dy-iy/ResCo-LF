# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 180 | 67 |
| LF 覆盖 | 688 → 718 | 220 → 240 |
| LF 新增 / 丢失覆盖 | 30 / 0 | 20 / 0 |
| 聚合输出 | 688 → 718 | 220 → 240 |
| 新增 / 丢失输出 | 30 / 0 | 20 / 0 |
| 预测变化样本 | 31 | 20 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 11 | 2 → 3 |
| 概率变化样本 | 390 | 138 |
| 最大概率差的均值 | 0.013361 | 0.029377 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.10% | 76.95% |
| 全量 Macro-F1 | 83.41% | 86.97% |

验证集：修复 18 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 9e4aabcfed7def6cd4483cb6136cd945e93e483e2a670535092dcf7994cdedc8 | 0e2d0356f4c3e1aee30446762f8160d7abc34e00b5c4ff5fa3e94355eeb58758 |
| results/lf_votes.csv | fa96451638ff4e55641c030bc061b0244b965923049c2f7b6fa7c04d7b0d4301 | 44453796cc554620b711c7c3f95d4fd8e1e0dc72a974d93b54e2650769fa8d0d |
| Snorkel/weak_labels.csv | 268fce9be64bcca9529ea3023a093f03321bc17fae41ffb615015c29c311ecda | e975d4893cb81723a27b49ebc844a979fc42f2d4194fcaf6aa8c30f5eff1dce9 |

</details>
