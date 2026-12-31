# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2745 | 364 |
| LF 覆盖 | 4504 → 5767 | 641 → 822 |
| LF 新增 / 丢失覆盖 | 1263 / 0 | 181 / 0 |
| 聚合输出 | 4472 → 5738 | 640 → 821 |
| 新增 / 丢失输出 | 1266 / 0 | 181 / 0 |
| 预测变化样本 | 1266 | 181 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 82 → 82 | 5 → 6 |
| 概率变化样本 | 1269 | 182 |
| 最大概率差的均值 | 0.055858 | 0.056700 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.64% | 50.94% |
| 全量 Macro-F1 | 70.76% | 76.29% |

验证集：修复 181 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 91595e34b194d3206c4bc6e7c170ab7ea408d9ea736b5665886323ae82b7e5c7 | 176445dceab07911496e1085c80c0a09d4e224e1a29e317921265dcd47ad32be |
| results/lf_votes.csv | daaf80c0af9799f7ef3712802792cd706c48c1640aa263ca29a6e2104a2b32a5 | 99a6aa66d7af387bbb2f6ed3a98a494af4175d13c67126a8a1449165137d7199 |
| simple_vote/weak_labels.csv | 555971d10816da94bd2cf60485f62a14d3d71a666d9b2d8a081bfeca95440c6c | bcd9b17c27f5d27b517a5ac9162424053a75619b39b1dbdc0df4a438f7280a07 |

</details>
