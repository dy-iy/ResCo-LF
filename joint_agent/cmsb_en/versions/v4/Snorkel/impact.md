# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 14 | 4 |
| LF 覆盖 | 791 → 797 | 100 → 104 |
| LF 新增 / 丢失覆盖 | 6 / 0 | 4 / 0 |
| 聚合输出 | 791 → 797 | 100 → 104 |
| 新增 / 丢失输出 | 6 / 0 | 4 / 0 |
| 预测变化样本 | 6 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 7 | 1 → 1 |
| 概率变化样本 | 305 | 51 |
| 最大概率差的均值 | 0.001840 | 0.004976 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.92% | 33.08% |
| 全量 Macro-F1 | 45.60% | 46.79% |

验证集：修复 3 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_aversion_women_group | 10 | 2 |
| lf_sexist_dismiss_women_interests | 2 | 1 |
| lf_nonsexist_sexism_callout | 2 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8b0af1808b1016a8dfa8ba638454759a5f68729060fe84ff9b55d70c5fdb0176 | bb3b9d33da1059b5b3c9a22e537914ae2baf2d1274e15127b673f3deba8444f9 |
| results/lf_votes.csv | 209295e9c5c13064d93cabf37e4ae0d5cf07599e914d49007588d65ae1265a46 | c9fc63a3b2819cfa247443791a656d6a6194eb3f9b9e1944c4bced8991e5537a |
| Snorkel/weak_labels.csv | c05d8aaf2da32aa57ac9559aff0a327b1e8a5f4adefa158579652acafc457252 | 3c672e77493ddb86d961f546ce459d1ec5968c00cb0a7cceb2f761466acd24c5 |

</details>
