# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2745 | 364 |
| LF 覆盖 | 4504 → 5767 | 641 → 822 |
| LF 新增 / 丢失覆盖 | 1263 / 0 | 181 / 0 |
| 聚合输出 | 4504 → 5767 | 641 → 822 |
| 新增 / 丢失输出 | 1263 / 0 | 181 / 0 |
| 预测变化样本 | 1264 | 182 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 82 → 82 | 5 → 6 |
| 概率变化样本 | 2145 | 353 |
| 最大概率差的均值 | 0.002605 | 0.003019 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.95% | 50.31% |
| 全量 Macro-F1 | 54.51% | 60.63% |

验证集：修复 182 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_affect_ack_banter | 1708 | 232 |
| lf_timestamp_identity_question | 150 | 22 |
| lf_sound_audio_quality_opinion | 253 | 30 |
| lf_video_episode_age_talk | 30 | 11 |
| lf_opinion_topic_net_balance | 827 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0a301d11716dbff9378157e3cb2bd416ef7757bf4ff137ebd05808fb89461af0 | 089613dd56cba626fc81a0f25a8c02e0a79fcaea78933e432e229809408cf253 |
| results/lf_votes.csv | daaf80c0af9799f7ef3712802792cd706c48c1640aa263ca29a6e2104a2b32a5 | 99a6aa66d7af387bbb2f6ed3a98a494af4175d13c67126a8a1449165137d7199 |
| Snorkel/weak_labels.csv | f621744ec0b8fdc524f343736638636321986ac4f813a0bc4bc3f90f7de848ae | 3b0b999b305c13b986a3ba380173df47f2bb56b73c2c64396a58f3882f9d5a6a |

</details>
