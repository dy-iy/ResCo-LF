# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 121 | 24 |
| LF 覆盖 | 2024 → 2114 | 299 → 312 |
| LF 新增 / 丢失覆盖 | 93 / 3 | 16 / 3 |
| 聚合输出 | 2021 → 2110 | 299 → 312 |
| 新增 / 丢失输出 | 92 / 3 | 16 / 3 |
| 预测变化样本 | 95 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 4 | 0 → 0 |
| 概率变化样本 | 99 | 19 |
| 最大概率差的均值 | 0.003488 | 0.004750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.00% | 14.75% |
| 全量 Macro-F1 | 20.36% | 21.61% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 7 | 3 |
| lf_new_neutral_discourse_0 | 89 | 14 |
| lf_new_dehumanize_objectify_1 | 22 | 5 |
| lf_new_gendered_target_insult_1 | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d9caa8e9d7899b7e474110f24467fd39397f7cc2df0f20cc67f1844a7ebb8a27 | 8132cb95d1ccaab910baf6d712a9613ddfd442eb160bf46c7f161288837c4ea1 |
| results/lf_votes.csv | 746ac328926aa8bc121ed142332822ef9b123318ed4991e14969cb50b0d001a9 | b6d29f7a2425ae70277b92b4e0e64e7cac99da1a43b058283027d092549049e4 |
| simple_vote/weak_labels.csv | 7efefa9eb255e3e45b1dbee8cfde7df66d3c72eb031ed92d98d420aa35b7d11a | 322f712430411ade0e15b0227dd0e37db603fa515ce5271cca329b951d287221 |

</details>
