# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3516 | 498 |
| LF 覆盖 | 4759 → 6357 | 675 → 912 |
| LF 新增 / 丢失覆盖 | 1598 / 0 | 237 / 0 |
| 聚合输出 | 4759 → 6357 | 675 → 912 |
| 新增 / 丢失输出 | 1598 / 0 | 237 / 0 |
| 预测变化样本 | 1615 | 238 |
| 类别翻转 | 17 | 1 |
| 投票未变但聚合预测变化 | 1 | 1 |
| LF 冲突 | 42 → 58 | 3 → 3 |
| 概率变化样本 | 3588 | 528 |
| 最大概率差的均值 | 0.004490 | 0.003243 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.01% | 55.74% |
| 全量 Macro-F1 | 49.01% | 53.75% |

验证集：修复 237 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_short_reaction | 1807 | 271 |
| lf_contrastive_opinion_non_spam | 1103 | 143 |
| lf_conversational_hedge_stance | 628 | 80 |
| lf_ownership_experience_non_spam | 437 | 49 |
| lf_open_discussion_question | 128 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cd5f43eca62e45352a0cf96c2ca8b7831872c05e104e5d9c1ac17e16bb4abdd7 | 127f3636374d98100ab5cbcb68a058f892026c9b6b7027b0dd51567b4792efa9 |
| results/lf_votes.csv | 43e6c33f14fdee1fa1c5d38d759bd4ad47b00252498c2eabaf564479e6d314f5 | 934c76851ffaf6b344949507243ab2b7bb18cb59cf8460bfa4ee0ae4e984623c |
| Snorkel/weak_labels.csv | 0c6de249c355ec0d330939a302790d805908c01afe85420f354c56f1a9397a6c | c9e9f67bfe42debc6a6f1c8e32b2b8db5fb8bb9df0c6d5894971325f1fbec450 |

</details>
