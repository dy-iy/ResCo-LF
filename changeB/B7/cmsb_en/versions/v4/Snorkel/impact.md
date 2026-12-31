# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 117 | 27 |
| LF 覆盖 | 668 → 688 | 88 → 96 |
| LF 新增 / 丢失覆盖 | 41 / 21 | 14 / 6 |
| 聚合输出 | 668 → 688 | 88 → 96 |
| 新增 / 丢失输出 | 41 / 21 | 14 / 6 |
| 预测变化样本 | 65 | 20 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 8 → 9 | 0 → 0 |
| 概率变化样本 | 672 | 98 |
| 最大概率差的均值 | 0.019646 | 0.032881 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.31% | 29.23% |
| 全量 Macro-F1 | 40.53% | 42.30% |

验证集：修复 8 · 退化 3 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_show_hashtag | 22 | 4 |
| lf_new_nonsexist_gender_maxim | 1 | 2 |
| lf_new_sexist_role_dismissal | 12 | 5 |
| lf_new_sexist_norm_prohibition | 9 | 5 |
| lf_new_nonsexist_women_advocacy | 71 | 10 |
| lf_new_nonsexist_sexism_callout | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f4646540601eebbaa64101693885355052a8e8d04267cd2b406500343ad3d465 | 74b1b94935d287f65b515cc756f758178ebb3ae0133a650bbb64be4ea3c74590 |
| results/lf_votes.csv | 8ef2f1a640a1401eebd029e1a3818e60cd75695519bdc81bbf5341d7d0d41aac | 30710fc9972b28e38a2ca71a477239aac76984177dad970c28a86c1c74ec83ad |
| Snorkel/weak_labels.csv | 618caf5300af6e10371fefdba7687c10482969f48705124e40f3372e2b12ee28 | b4930468710a2f37c72fdd90d82ec6e7dab08d3d03fa9387799e08a6ed84900d |

</details>
