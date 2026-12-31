# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1145 | 154 |
| LF 覆盖 | 2532 → 2970 | 291 → 364 |
| LF 新增 / 丢失覆盖 | 441 / 3 | 73 / 0 |
| 聚合输出 | 2532 → 2970 | 291 → 364 |
| 新增 / 丢失输出 | 441 / 3 | 73 / 0 |
| 预测变化样本 | 507 | 82 |
| 类别翻转 | 63 | 9 |
| 投票未变但聚合预测变化 | 14 | 2 |
| LF 冲突 | 31 → 74 | 5 → 14 |
| 概率变化样本 | 2797 | 345 |
| 最大概率差的均值 | 0.051836 | 0.060714 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 28.64% |
| 全量 Macro-F1 | 33.18% | 42.20% |

验证集：修复 74 · 退化 2 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 31 | 2 |
| lf_neg_balance_twist | 637 | 79 |
| lf_pos_balance_twist | 322 | 44 |
| lf_neg_short_opinion_pattern | 133 | 17 |
| lf_neg_insufficient_structure | 82 | 12 |
| lf_pos_praise_pattern_v2 | 28 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b70a1dc5139702ca3db7fd68c4b5b869acc08bdbc9866eb7cacfa15b4ba79ac5 | 0d41bdc7d73a0757b52170e5df8c37311bf01cee88aaaf1bf786a8a0a078443f |
| results/lf_votes.csv | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d | 78ad407f60764b8a3e6fca09b0e33babadaff50ba449fbe57cc5a706369f164f |
| Snorkel/weak_labels.csv | cefc746caad2c6966e8b4478b7964e4681be85049649409d6fbcdae85436e728 | 7eb9884b4f2b76227e9b2a1679030120d283396c6f0aba0ccfd82e4cda43a825 |

</details>
