# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1873 | 323 |
| LF 覆盖 | 961 → 2641 | 77 → 370 |
| LF 新增 / 丢失覆盖 | 1690 / 10 | 296 / 3 |
| 聚合输出 | 953 → 2630 | 76 → 369 |
| 新增 / 丢失输出 | 1691 / 14 | 296 / 3 |
| 预测变化样本 | 1705 | 300 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 41 | 2 → 2 |
| 概率变化样本 | 1705 | 300 |
| 最大概率差的均值 | 0.075300 | 0.093945 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 22.85% |
| 全量 Macro-F1 | 18.97% | 57.25% |

验证集：修复 296 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 12 | 4 |
| lf_shortlink_signup_scam | 54 | 9 |
| lf_giftcard_voucher_spam | 44 | 9 |
| lf_slang_reaction_short | 1305 | 251 |
| lf_casual_opinion_lex | 563 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | ea1eeb23c9a44cf9dde990a2a4fd8c50d2b5a528ea15f40a4bd9d68837ac4fec |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 75bfcd0a79e7547410268f0d129c88556b1021da72e4f3324037d92bf9beae55 |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | 3c83b972c816e53411efdd01777db9d89dc742899b8effd331a1bc3337ae6fd7 |

</details>
