# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1454 | 206 |
| LF 覆盖 | 6496 → 6949 | 923 → 994 |
| LF 新增 / 丢失覆盖 | 453 / 0 | 71 / 0 |
| 聚合输出 | 6496 → 6949 | 923 → 994 |
| 新增 / 丢失输出 | 453 / 0 | 71 / 0 |
| 预测变化样本 | 453 | 71 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 17 | 1 → 1 |
| 概率变化样本 | 2109 | 299 |
| 最大概率差的均值 | 0.000855 | 0.000877 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.62% | 61.05% |
| 全量 Macro-F1 | 61.68% | 63.46% |

验证集：修复 71 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_affirmative_reply_short | 634 | 107 |
| lf_device_comparison_value | 486 | 58 |
| lf_song_timestamp_curiosity | 119 | 25 |
| lf_music_praise_short | 48 | 5 |
| lf_first_person_experience_review | 312 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cee463d80a969ba00d90e1dd66d82c8a6455ed92a7f8a987d1e7d39f8fd096e6 | ff00fa0e6facd37c5dd9599920ecd42d9f68619d7682fc90ff6170528860ef2f |
| results/lf_votes.csv | 641d19f25f829e0f98ffcb8d23d985e014e16207b9f45e9e92f74be388dbba95 | ac09ff35abd561b1863f28fdd37a19fe04c4196ee6cddfc14a0cdce676ebbfad |
| Snorkel/weak_labels.csv | de95dfc37bc12bb06763d86eaeaf79b4253c1fc59fd29e6538594c76263c8ae2 | 38116208af43ca11ec70637ab586bae82fe928854fe1eea25abc1d314cc1c0a8 |

</details>
