# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2644 | 330 |
| LF 覆盖 | 5685 → 6441 | 825 → 915 |
| LF 新增 / 丢失覆盖 | 766 / 10 | 92 / 2 |
| 聚合输出 | 5671 → 6433 | 825 → 915 |
| 新增 / 丢失输出 | 776 / 14 | 92 / 2 |
| 预测变化样本 | 794 | 94 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 35 → 41 | 1 → 1 |
| 概率变化样本 | 824 | 96 |
| 最大概率差的均值 | 0.035849 | 0.029754 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.37% | 57.12% |
| 全量 Macro-F1 | 78.78% | 82.77% |

验证集：修复 92 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_funnel_testimonial_spam | 48 | 6 |
| lf_short_approval_non_spam | 1126 | 162 |
| lf_first_person_possession_non_spam | 737 | 83 |
| lf_technical_metric_explanation_non_spam | 286 | 25 |
| lf_contrastive_opinion_non_spam | 765 | 84 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 36a2d2fac89fdd5c68b40865eb95047ac2d93b33581f18d313250130ec4b4ed3 | 1bf047948d0612e849c3ab545ad5d0e04bebb8c9434ba0467bf278b622701670 |
| results/lf_votes.csv | 1b65e052f23bfc9b078bc3cff0b0fd304dea98775f365913239766185edd3b58 | 166a6e56e76fbc6cc1f6808b1b47ab04f9b3e40171ff0c921c0c35c574ff42bc |
| simple_vote/weak_labels.csv | dc817676c44b580e64a64feffc5018d125e82d11225d179fed6652922bb3086d | 1a492887e8422f1da326e96647b5e502514c679ab32b7e4c7bac96c964f5d69c |

</details>
