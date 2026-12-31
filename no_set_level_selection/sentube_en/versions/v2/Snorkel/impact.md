# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1873 | 323 |
| LF 覆盖 | 961 → 2641 | 77 → 370 |
| LF 新增 / 丢失覆盖 | 1690 / 10 | 296 / 3 |
| 聚合输出 | 961 → 2641 | 77 → 370 |
| 新增 / 丢失输出 | 1690 / 10 | 296 / 3 |
| 预测变化样本 | 1739 | 300 |
| 类别翻转 | 39 | 1 |
| 投票未变但聚合预测变化 | 29 | 1 |
| LF 冲突 | 37 → 41 | 2 → 2 |
| 概率变化样本 | 2643 | 372 |
| 最大概率差的均值 | 0.005710 | 0.006889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 21.97% |
| 全量 Macro-F1 | 12.65% | 33.68% |

验证集：修复 283 · 退化 1 · 新增误标 14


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
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | 7ecf90d091915bd085df0ff4804dd5f0571bdb521436591a5505755c561017c0 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 75bfcd0a79e7547410268f0d129c88556b1021da72e4f3324037d92bf9beae55 |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | 3077dbc5d046e7c228bc3b1543a404aa6cb607934fbc9318efd67bc165eef337 |

</details>
