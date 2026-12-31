# v2 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 387 | 59 |
| LF 覆盖 | 2024 → 2356 | 299 → 340 |
| LF 新增 / 丢失覆盖 | 332 / 0 | 46 / 5 |
| 聚合输出 | 2021 → 2332 | 299 → 337 |
| 新增 / 丢失输出 | 329 / 18 | 45 / 7 |
| 预测变化样本 | 347 | 52 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 27 | 0 → 3 |
| 概率变化样本 | 352 | 52 |
| 最大概率差的均值 | 0.012506 | 0.013000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.00% | 15.30% |
| 全量 Macro-F1 | 20.36% | 22.57% |

验证集：修复 29 · 退化 3 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 3 | 5 |
| lf_new_neutral_question_0 | 234 | 25 |
| lf_new_misogynist_hostility_1 | 125 | 22 |
| lf_new_gender_stereotype_1 | 16 | 3 |
| lf_new_women_generalization_1 | 15 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d9caa8e9d7899b7e474110f24467fd39397f7cc2df0f20cc67f1844a7ebb8a27 | ba7c2451510186da377dcd799f95d7d423e51d5d245fee2b3470d3fffcd0447f |
| results/lf_votes.csv | 746ac328926aa8bc121ed142332822ef9b123318ed4991e14969cb50b0d001a9 | c60afa1c3eb653828a4f07db6263b23d58f4388b2b375a782683c95aa5da5646 |
| simple_vote/weak_labels.csv | 7efefa9eb255e3e45b1dbee8cfde7df66d3c72eb031ed92d98d420aa35b7d11a | e5f894b589ff2198abaf88dacc894e4164d7ccde6a121da46b408f0f57e0f6dd |

</details>
