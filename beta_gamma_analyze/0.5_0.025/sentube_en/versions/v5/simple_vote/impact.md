# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1454 | 206 |
| LF 覆盖 | 6496 → 6949 | 923 → 994 |
| LF 新增 / 丢失覆盖 | 453 / 0 | 71 / 0 |
| 聚合输出 | 6492 → 6943 | 923 → 994 |
| 新增 / 丢失输出 | 453 / 2 | 71 / 0 |
| 预测变化样本 | 455 | 71 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 17 | 1 → 1 |
| 概率变化样本 | 458 | 71 |
| 最大概率差的均值 | 0.020147 | 0.022160 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.62% | 62.05% |
| 全量 Macro-F1 | 82.10% | 83.88% |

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
| simple_vote/metrics.json | 615c523e2f2a8009538a72e523042e8b45b03567de33c98e211cb3bc9c0633c6 | b8a780d909f13f49b2b3066b3f878542e05efb7ce51976e70c028d49a42f9924 |
| results/lf_votes.csv | 641d19f25f829e0f98ffcb8d23d985e014e16207b9f45e9e92f74be388dbba95 | ac09ff35abd561b1863f28fdd37a19fe04c4196ee6cddfc14a0cdce676ebbfad |
| simple_vote/weak_labels.csv | d485505a6e3ae847111e8f324e86c7c761a136c7196e4720e8023c7bface1b95 | 6df3e13516e0f01956d3b5ba4aa886eaf2b7d156bcd0e5bf70457e2168ed9450 |

</details>
