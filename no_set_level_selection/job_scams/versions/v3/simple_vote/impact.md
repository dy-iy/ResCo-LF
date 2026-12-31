# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 524 | 75 |
| LF 覆盖 | 3072 → 3397 | 408 → 460 |
| LF 新增 / 丢失覆盖 | 326 / 1 | 52 / 0 |
| 聚合输出 | 3000 → 3316 | 395 → 446 |
| 新增 / 丢失输出 | 327 / 11 | 52 / 1 |
| 预测变化样本 | 338 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 74 → 89 | 13 → 14 |
| 概率变化样本 | 343 | 53 |
| 最大概率差的均值 | 0.015050 | 0.018610 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.26% | 29.85% |
| 全量 Macro-F1 | 39.60% | 42.68% |

验证集：修复 52 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 4 | 2 |
| lf_scam_paid_gig_lex | 11 | 3 |
| lf_scam_cv_email_deadline | 12 | 1 |
| lf_non_scam_formal_employer | 503 | 71 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2ddefeff3bc1bb2d65cfde383f24df365e5b19beb4f8b726f90be63fa0931022 | d0cf15b197a9cda1ca0f6b12be70dd1a475e349e9b1988afe357e6ad45b051ee |
| results/lf_votes.csv | 65b10f01fe1fb7e4c4ad852338a9e54f281a7e278d004ed64e92a4e42de2638f | 54c1f1c5125a4912050cc0c02b2a19412a37f0feb1b4d732fd3e3c513a521032 |
| simple_vote/weak_labels.csv | 11741af8358793bb5de5843ab70232335173a1afbf8bf71fcfda202f115b137b | ac4ecf3c14c48f31d30eaa24b31e52dea3b89d0e166a22e2a7d5855bb6e59ad1 |

</details>
