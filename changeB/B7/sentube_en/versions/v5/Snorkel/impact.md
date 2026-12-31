# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2644 | 330 |
| LF 覆盖 | 5685 → 6441 | 825 → 915 |
| LF 新增 / 丢失覆盖 | 766 / 10 | 92 / 2 |
| 聚合输出 | 5685 → 6441 | 825 → 915 |
| 新增 / 丢失输出 | 766 / 10 | 92 / 2 |
| 预测变化样本 | 797 | 96 |
| 类别翻转 | 21 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 35 → 41 | 1 → 1 |
| 概率变化样本 | 2752 | 425 |
| 最大概率差的均值 | 0.003621 | 0.002696 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.56% | 56.05% |
| 全量 Macro-F1 | 62.35% | 61.43% |

验证集：修复 92 · 退化 4 · 新增误标 2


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
| Snorkel/metrics.json | 553ccf1c15bcc70c8113a6bd00aafd4545c0ba6e7b94b1e5a70d2e82aaab6cae | 5a6d739544587fe829926ca27bbfa7af09c6db4f4e0ec7d21478f382af213435 |
| results/lf_votes.csv | 1b65e052f23bfc9b078bc3cff0b0fd304dea98775f365913239766185edd3b58 | 166a6e56e76fbc6cc1f6808b1b47ab04f9b3e40171ff0c921c0c35c574ff42bc |
| Snorkel/weak_labels.csv | 90222cd14a4c5d04a4a14ba906c29fe6082fea5580c235699673d0bf7b0a6335 | 86705aa61cc750d7c149919212fcf54d5077a272305130547273218d3c5e6e24 |

</details>
