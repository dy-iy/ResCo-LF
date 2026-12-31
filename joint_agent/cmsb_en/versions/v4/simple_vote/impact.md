# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 14 | 4 |
| LF 覆盖 | 791 → 797 | 100 → 104 |
| LF 新增 / 丢失覆盖 | 6 / 0 | 4 / 0 |
| 聚合输出 | 785 → 790 | 99 → 103 |
| 新增 / 丢失输出 | 6 / 1 | 4 / 0 |
| 预测变化样本 | 7 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 7 | 1 → 1 |
| 概率变化样本 | 7 | 4 |
| 最大概率差的均值 | 0.001920 | 0.007692 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.92% | 38.46% |
| 全量 Macro-F1 | 51.20% | 53.12% |

验证集：修复 4 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 4b38ae9e05e7227e0220e43086efbc7894b1977057f7bf679c1ff123a48ece29 | 91f06f171895ad9e45ff21c3bab3218f230fa2d4d6b93b31049a9c72ee7583ea |
| results/lf_votes.csv | 209295e9c5c13064d93cabf37e4ae0d5cf07599e914d49007588d65ae1265a46 | c9fc63a3b2819cfa247443791a656d6a6194eb3f9b9e1944c4bced8991e5537a |
| simple_vote/weak_labels.csv | 6fe1fe7ff07ef9cf2c6ceb57819ea2c3990631cf171360cb2534a34e23b36150 | 10d099de4e7a5f200a1fd2fa8cf5d7ff41023359d57fdc5e764d1c58fdfb52da |

</details>
