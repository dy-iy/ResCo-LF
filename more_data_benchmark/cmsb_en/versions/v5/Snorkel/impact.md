# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 101 | 18 |
| LF 覆盖 | 630 → 700 | 88 → 103 |
| LF 新增 / 丢失覆盖 | 70 / 0 | 15 / 0 |
| 聚合输出 | 630 → 700 | 88 → 103 |
| 新增 / 丢失输出 | 70 / 0 | 15 / 0 |
| 预测变化样本 | 70 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 9 | 0 → 0 |
| 概率变化样本 | 656 | 96 |
| 最大概率差的均值 | 0.010907 | 0.021080 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.92% | 31.92% |
| 全量 Macro-F1 | 40.00% | 45.65% |

验证集：修复 13 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_group_trait_negative | 10 | 5 |
| lf_new_sexist_role_preference_exclusion | 5 | 4 |
| lf_new_sexist_hate_when_women | 9 | 1 |
| lf_new_nonsexist_like_a_man | 66 | 6 |
| lf_new_nonsexist_gender_epistemic_rhetorical | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f2f9a93fc0ebb606454cfb3e5b976c878893a269a1f9e2a1e4f9e89947717f19 | 5ecea395686bdd5d80065a226d86c658db43a5f4a6433f5fab1691431ebe319d |
| results/lf_votes.csv | 341ac4545b5138787a10a4de906554e8ced8c798cacdabfbe25df3647c8b5135 | cda5065b6a200612abe6c76fcf372c6457301aa9f13f75172d6cf522fe58f98c |
| Snorkel/weak_labels.csv | af9650e837984f3a6c4cd537971963c98f4bdb7df8a4e6df4dfef5da4a13b070 | 1610aad4285c6036811e4eb24e5258d8b0d320ff8aaf8deff4425632cc259d13 |

</details>
