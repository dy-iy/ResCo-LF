# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1729 | 254 |
| LF 覆盖 | 11261 → 11062 | 1638 → 1611 |
| LF 新增 / 丢失覆盖 | 94 / 293 | 15 / 42 |
| 聚合输出 | 10848 → 10599 | 1584 → 1555 |
| 新增 / 丢失输出 | 253 / 502 | 35 / 64 |
| 预测变化样本 | 785 | 101 |
| 类别翻转 | 30 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 628 → 710 | 83 → 82 |
| 概率变化样本 | 904 | 123 |
| 最大概率差的均值 | 0.031892 | 0.029663 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.02% | 80.22% |
| 全量 Macro-F1 | 82.04% | 82.34% |

验证集：修复 24 · 退化 57 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 565 | 82 |
| lf_neg_service_failure | 161 | 28 |
| lf_neg_food_health_lexicon | 169 | 29 |
| lf_neg_core_lexicon_weighted | 572 | 90 |
| lf_neg_noise_comfort_lexicon | 569 | 70 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eb41194ae8ea25e43e7d906f5ceed9afd0e65d0b98605dc70d6117f603c606eb | 05dac127c75984493c1ef8afd1781c0f333c2a369b79e96761c002ae26030dd5 |
| results/lf_votes.csv | 2b39d5b41d7b4ee6f84508fbf073e3e7ccf792526da1554322eab79878ab26a5 | 5c50723f0aee819b9d1707a6f3f083c423fe4d5b3a3a6625aa622e7fba891ca7 |
| simple_vote/weak_labels.csv | 8d706afa454be14c76fa78339a5df95eff75ce355988017f1efa6e1f628b11d5 | c6c0654e8aa82a5306f1d7c3716b5b4897cd538ce5b3b98c4d419361bf4b6259 |

</details>
