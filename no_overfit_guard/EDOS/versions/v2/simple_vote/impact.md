# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1774 | 256 |
| LF 覆盖 | 288 → 2024 | 46 → 299 |
| LF 新增 / 丢失覆盖 | 1736 / 0 | 253 / 0 |
| 聚合输出 | 286 → 2021 | 46 → 299 |
| 新增 / 丢失输出 | 1735 / 0 | 253 / 0 |
| 预测变化样本 | 1735 | 253 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 7 | 0 → 0 |
| 概率变化样本 | 1739 | 253 |
| 最大概率差的均值 | 0.062060 | 0.063250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 14.00% |
| 全量 Macro-F1 | 6.68% | 20.36% |

验证集：修复 235 · 退化 0 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 1712 | 246 |
| lf_new_women_negative_predicate_1 | 49 | 5 |
| lf_new_sexual_degradation_1 | 19 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | d9caa8e9d7899b7e474110f24467fd39397f7cc2df0f20cc67f1844a7ebb8a27 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 746ac328926aa8bc121ed142332822ef9b123318ed4991e14969cb50b0d001a9 |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | 7efefa9eb255e3e45b1dbee8cfde7df66d3c72eb031ed92d98d420aa35b7d11a |

</details>
