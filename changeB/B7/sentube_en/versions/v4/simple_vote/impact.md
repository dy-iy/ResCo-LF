# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1937 | 242 |
| LF 覆盖 | 5023 → 5685 | 733 → 825 |
| LF 新增 / 丢失覆盖 | 662 / 0 | 92 / 0 |
| 聚合输出 | 5016 → 5671 | 733 → 825 |
| 新增 / 丢失输出 | 661 / 6 | 92 / 0 |
| 预测变化样本 | 668 | 92 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 35 | 0 → 1 |
| 概率变化样本 | 682 | 93 |
| 最大概率差的均值 | 0.029710 | 0.028922 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.76% | 51.37% |
| 全量 Macro-F1 | 74.94% | 78.78% |

验证集：修复 90 · 退化 0 · 新增误标 2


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
| simple_vote/metrics.json | 91aeb3cdbb8a00a3e97fa8c08bf705bfadad5f0efc6dafbac478222291272119 | 36a2d2fac89fdd5c68b40865eb95047ac2d93b33581f18d313250130ec4b4ed3 |
| results/lf_votes.csv | 4a6e873709415f735e114545ebffa8c028da8a1110de9cec9bf7eb30d7211728 | 1b65e052f23bfc9b078bc3cff0b0fd304dea98775f365913239766185edd3b58 |
| simple_vote/weak_labels.csv | 962d6e033c352cdb3dc0ef6c51192b21640c0c5fea65c5e5be0e0c1de7fd9a71 | dc817676c44b580e64a64feffc5018d125e82d11225d179fed6652922bb3086d |

</details>
