# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3768 | 582 |
| LF 覆盖 | 2384 → 5635 | 365 → 853 |
| LF 新增 / 丢失覆盖 | 3253 / 2 | 491 / 3 |
| 聚合输出 | 2362 → 5566 | 362 → 840 |
| 新增 / 丢失输出 | 3249 / 45 | 487 / 9 |
| 预测变化样本 | 3302 | 498 |
| 类别翻转 | 8 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 98 | 3 → 17 |
| 概率变化样本 | 3313 | 499 |
| 最大概率差的均值 | 0.118065 | 0.124667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.95% | 35.65% |
| 全量 Macro-F1 | 25.33% | 40.14% |

验证集：修复 400 · 退化 6 · 新增误标 89


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 4 | 4 |
| lf_new_not_sexist_nongendered_profanity | 2679 | 404 |
| lf_new_sexist_resource_hypergamy | 47 | 11 |
| lf_new_not_sexist_gender_discussion_cue | 1336 | 211 |
| lf_new_sexist_dehumanizing_metaphor | 29 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 671e49b9d8565772a400a9ae077c02a3508b9ff8c2f2985415cca9238ef7e759 | c743dcf8384c7c175da76f3cb43cef3447a4c946fdc9bc61310bc51e907e1f5a |
| results/lf_votes.csv | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 | b2cffd0c9173558c92dc0094b384c573c7965980cf3f7efde5d363feb9bf8d6d |
| simple_vote/weak_labels.csv | 68835cbc2645570d9d1693617126f46310fd10371ea8de0fe9e2dff8f09cd043 | 6e15f0e1d70a0448e3a1323de023cb863f539d9a58b00e2313eae9d7b4f64b93 |

</details>
