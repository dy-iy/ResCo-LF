# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1937 | 242 |
| LF 覆盖 | 5023 → 5685 | 733 → 825 |
| LF 新增 / 丢失覆盖 | 662 / 0 | 92 / 0 |
| 聚合输出 | 5023 → 5685 | 733 → 825 |
| 新增 / 丢失输出 | 662 / 0 | 92 / 0 |
| 预测变化样本 | 668 | 93 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 35 | 0 → 1 |
| 概率变化样本 | 2846 | 435 |
| 最大概率差的均值 | 0.002189 | 0.002540 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.94% | 50.56% |
| 全量 Macro-F1 | 58.18% | 62.35% |

验证集：修复 90 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_funnel_testimonial_spam | 50 | 10 |
| lf_vehicle_neutral_context_non_spam | 601 | 144 |
| lf_device_question_compatibility_non_spam | 684 | 51 |
| lf_device_comparison_non_spam | 698 | 44 |
| lf_tech_usage_evaluation_non_spam | 413 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 18af894d667f15eed506191738de4b09c30256f283e7c8eb412cc90825fb3007 | 553ccf1c15bcc70c8113a6bd00aafd4545c0ba6e7b94b1e5a70d2e82aaab6cae |
| results/lf_votes.csv | 4a6e873709415f735e114545ebffa8c028da8a1110de9cec9bf7eb30d7211728 | 1b65e052f23bfc9b078bc3cff0b0fd304dea98775f365913239766185edd3b58 |
| Snorkel/weak_labels.csv | 775c722220ee6c0c187cff2b39bb46bcb14207b8452095534737a47644498ee8 | 90222cd14a4c5d04a4a14ba906c29fe6082fea5580c235699673d0bf7b0a6335 |

</details>
