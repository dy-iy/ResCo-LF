# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1658 | 187 |
| LF 覆盖 | 2822 → 3258 | 366 → 415 |
| LF 新增 / 丢失覆盖 | 445 / 9 | 50 / 1 |
| 聚合输出 | 2822 → 3258 | 366 → 415 |
| 新增 / 丢失输出 | 445 / 9 | 50 / 1 |
| 预测变化样本 | 492 | 53 |
| 类别翻转 | 38 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 129 → 164 | 15 → 19 |
| 概率变化样本 | 2600 | 333 |
| 最大概率差的均值 | 0.034006 | 0.030498 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.92% | 32.39% |
| 全量 Macro-F1 | 42.75% | 46.19% |

验证集：修复 39 · 退化 2 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_pos_discourse_net_v3 | 1035 | 115 |
| lf_neg_discourse_net_v3 | 389 | 51 |
| lf_pos_recommend_imperative | 85 | 15 |
| lf_neg_negated_merit | 95 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4609054bc80f1b6bed352830aad45cff38460673dcb90b34c83cfcba3f4b9845 | 8d186cd5b93cca8ce141ede3e39c2918b43e361c8a8816264be64b20aad28101 |
| results/lf_votes.csv | 555365c65359c3184ce11364c9cc8ce94b44770542a30f9e06826e03f829756d | 7775e4cfe547cc98e86568c8a6a46d800e53568d3a4a8ac8e3f78c1e53546e79 |
| Snorkel/weak_labels.csv | ddf64dfc94e6e323325c3da6b777646638609b66d4e186cb85f6aab256c31f69 | 7fab473897c2a9dbce08ea13fe49a442bc9165f4305ceb46b453fd67e9f26d62 |

</details>
