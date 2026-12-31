# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 977 | 125 |
| LF 覆盖 | 2641 → 3311 | 370 → 459 |
| LF 新增 / 丢失覆盖 | 673 / 3 | 91 / 2 |
| 聚合输出 | 2641 → 3311 | 370 → 459 |
| 新增 / 丢失输出 | 673 / 3 | 91 / 2 |
| 预测变化样本 | 688 | 96 |
| 类别翻转 | 12 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 41 → 13 | 2 → 1 |
| 概率变化样本 | 2558 | 388 |
| 最大概率差的均值 | 0.003298 | 0.003517 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.97% | 27.59% |
| 全量 Macro-F1 | 33.68% | 43.39% |

验证集：修复 92 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_review_feedback | 37 | 2 |
| lf_promo_code_price_spam | 12 | 6 |
| lf_comparison_deliberation_non_spam | 112 | 13 |
| lf_wish_ownership_non_spam | 825 | 103 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7ecf90d091915bd085df0ff4804dd5f0571bdb521436591a5505755c561017c0 | 195f7923e6090982bb75442ec395e85bfa552796d8993a704da2dfa34addd77a |
| results/lf_votes.csv | 75bfcd0a79e7547410268f0d129c88556b1021da72e4f3324037d92bf9beae55 | dac8b2f449a5b155790835962ecba770aa5d6c759b75c0f8b4689686e9ad06e3 |
| Snorkel/weak_labels.csv | 3077dbc5d046e7c228bc3b1543a404aa6cb607934fbc9318efd67bc165eef337 | 513bcd0ad911d834f5d57284e5232b0e21831546deef6dd15ed82dd357bd7fb6 |

</details>
