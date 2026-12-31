# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 81 | 22 |
| LF 覆盖 | 688 → 727 | 96 → 107 |
| LF 新增 / 丢失覆盖 | 44 / 5 | 12 / 1 |
| 聚合输出 | 682 → 718 | 96 → 107 |
| 新增 / 丢失输出 | 45 / 9 | 12 / 1 |
| 预测变化样本 | 54 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 10 | 0 → 0 |
| 概率变化样本 | 55 | 13 |
| 最大概率差的均值 | 0.014445 | 0.025000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.77% | 39.62% |
| 全量 Macro-F1 | 50.98% | 55.29% |

验证集：修复 10 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_women_advocacy | 12 | 2 |
| lf_new_sexist_activity_exclusion | 49 | 12 |
| lf_new_sexist_group_negative_predicate | 6 | 2 |
| lf_new_nonsexist_female_competence | 14 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9967dace13404e0328a227e87032af186b04f925bef3bf943ec3974559d28bfb | 85824eab803dc481bde3d83dc6781c200250556e57afb57d3bfd9067ac6e72f7 |
| results/lf_votes.csv | 30710fc9972b28e38a2ca71a477239aac76984177dad970c28a86c1c74ec83ad | 2b47c24a6c6e979b7f7ee533b571cccb6219f46d9bbc144304234836f8299e80 |
| simple_vote/weak_labels.csv | a343aa44dedb84f648bf503bfc985f090d4e42e6b2eb0f6aa32786170aa34465 | 2fdce3b3cd22eab9ca339b6a584cf56df36cb240a0c4c069b7f84a41076e244b |

</details>
