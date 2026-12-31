# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 977 | 125 |
| LF 覆盖 | 2641 → 3311 | 370 → 459 |
| LF 新增 / 丢失覆盖 | 673 / 3 | 91 / 2 |
| 聚合输出 | 2630 → 3299 | 369 → 458 |
| 新增 / 丢失输出 | 682 / 13 | 92 / 3 |
| 预测变化样本 | 695 | 95 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 41 → 13 | 2 → 1 |
| 概率变化样本 | 724 | 96 |
| 最大概率差的均值 | 0.031560 | 0.029859 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 22.85% | 28.53% |
| 全量 Macro-F1 | 57.25% | 64.46% |

验证集：修复 92 · 退化 1 · 新增误标 0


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
| simple_vote/metrics.json | ea1eeb23c9a44cf9dde990a2a4fd8c50d2b5a528ea15f40a4bd9d68837ac4fec | 62f06cc0c0beb3ea667ed16297b7839ebf6e02eee9420f69fee4ff1a733cc0a0 |
| results/lf_votes.csv | 75bfcd0a79e7547410268f0d129c88556b1021da72e4f3324037d92bf9beae55 | dac8b2f449a5b155790835962ecba770aa5d6c759b75c0f8b4689686e9ad06e3 |
| simple_vote/weak_labels.csv | 3c83b972c816e53411efdd01777db9d89dc742899b8effd331a1bc3337ae6fd7 | f6a40029515c63b57b68b24bae992ec1dbcfe901dd541b9ffdaa276435129a79 |

</details>
