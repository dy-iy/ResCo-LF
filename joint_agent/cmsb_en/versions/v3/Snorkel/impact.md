# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 94 | 29 |
| LF 覆盖 | 744 → 791 | 93 → 100 |
| LF 新增 / 丢失覆盖 | 57 / 10 | 16 / 9 |
| 聚合输出 | 744 → 791 | 93 → 100 |
| 新增 / 丢失输出 | 57 / 10 | 16 / 9 |
| 预测变化样本 | 68 | 27 |
| 类别翻转 | 1 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 6 | 0 → 1 |
| 概率变化样本 | 467 | 74 |
| 最大概率差的均值 | 0.015512 | 0.043503 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.54% | 31.92% |
| 全量 Macro-F1 | 37.17% | 45.60% |

验证集：修复 14 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 10 | 6 |
| lf_nonsexist_url_context | 3 | 4 |
| lf_nonsexist_women_positive | 11 | 5 |
| lf_sexist_gender_generalization | 54 | 11 |
| lf_nonsexist_like_a_man | 16 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a11d9cf44784a565c6d9ce517cf015d247ac28c09f25660bfd644942a8112c74 | 8b0af1808b1016a8dfa8ba638454759a5f68729060fe84ff9b55d70c5fdb0176 |
| results/lf_votes.csv | 5a60ad33739446cabb08da8e4b8a6d62a1a3a3c743264f508cecd62f077c0cb2 | 209295e9c5c13064d93cabf37e4ae0d5cf07599e914d49007588d65ae1265a46 |
| Snorkel/weak_labels.csv | 83d489f1c1f5c2763b10e926ef26216aab4c4bbd5ba82662da4e2ac58b611af7 | c05d8aaf2da32aa57ac9559aff0a327b1e8a5f4adefa158579652acafc457252 |

</details>
