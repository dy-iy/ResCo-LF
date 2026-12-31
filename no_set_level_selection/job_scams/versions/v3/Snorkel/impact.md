# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 524 | 75 |
| LF 覆盖 | 3072 → 3397 | 408 → 460 |
| LF 新增 / 丢失覆盖 | 326 / 1 | 52 / 0 |
| 聚合输出 | 3072 → 3397 | 408 → 460 |
| 新增 / 丢失输出 | 326 / 1 | 52 / 0 |
| 预测变化样本 | 328 | 52 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 74 → 89 | 13 → 14 |
| 概率变化样本 | 2847 | 392 |
| 最大概率差的均值 | 0.001932 | 0.002096 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.39% | 30.90% |
| 全量 Macro-F1 | 33.42% | 35.55% |

验证集：修复 50 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 4993b767b5dbf7dccc2fd196ae80f8ab3702ac9ae31db273b98744d874d8bad8 | a2522a9a22b4808255e1f3164e64bfc668777ce402a3728280db2a0596a6ed5d |
| results/lf_votes.csv | 65b10f01fe1fb7e4c4ad852338a9e54f281a7e278d004ed64e92a4e42de2638f | 54c1f1c5125a4912050cc0c02b2a19412a37f0feb1b4d732fd3e3c513a521032 |
| Snorkel/weak_labels.csv | 504eab1717644d90afbe6cb81fb2f9ffd6c79b88123f226c3734296df9e45eb5 | 31dd00845e152c3f7f1431fe6b0c0fcc03c6cf4066e16539fefe196e2f70eb7d |

</details>
