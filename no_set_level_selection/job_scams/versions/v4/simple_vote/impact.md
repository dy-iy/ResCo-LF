# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 5329 | 696 |
| LF 覆盖 | 3397 → 6494 | 460 → 853 |
| LF 新增 / 丢失覆盖 | 3097 / 0 | 393 / 0 |
| 聚合输出 | 3316 → 6356 | 446 → 830 |
| 新增 / 丢失输出 | 3141 / 101 | 397 / 13 |
| 预测变化样本 | 3247 | 410 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 89 → 224 | 14 → 30 |
| 概率变化样本 | 3269 | 410 |
| 最大概率差的均值 | 0.142376 | 0.142322 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.85% | 56.60% |
| 全量 Macro-F1 | 42.68% | 55.35% |

验证集：修复 387 · 退化 6 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_apply_link_directive | 66 | 7 |
| lf_scam_apply_process_lex_balance | 52 | 5 |
| lf_scam_jobboard_template_fields | 12 | 2 |
| lf_non_scam_role_detail_balance | 5257 | 689 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d0cf15b197a9cda1ca0f6b12be70dd1a475e349e9b1988afe357e6ad45b051ee | 99c289e14aa94075c76c379ca902a4ef708f7e131fb9bfcb3c45dddb9e0f8351 |
| results/lf_votes.csv | 54c1f1c5125a4912050cc0c02b2a19412a37f0feb1b4d732fd3e3c513a521032 | 144b5c7972a3c2e1ec097e7a73de313cd577a0ccde1e2898d0369f17189e2f5a |
| simple_vote/weak_labels.csv | ac4ecf3c14c48f31d30eaa24b31e52dea3b89d0e166a22e2a7d5855bb6e59ad1 | 30c4a549fb5f3dd58b7d60ddacfbb72a0787336e7e94fdfe9761c06df80513b5 |

</details>
