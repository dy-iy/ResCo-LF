# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 81 | 22 |
| LF 覆盖 | 688 → 727 | 96 → 107 |
| LF 新增 / 丢失覆盖 | 44 / 5 | 12 / 1 |
| 聚合输出 | 688 → 727 | 96 → 107 |
| 新增 / 丢失输出 | 44 / 5 | 12 / 1 |
| 预测变化样本 | 57 | 16 |
| 类别翻转 | 8 | 3 |
| 投票未变但聚合预测变化 | 6 | 3 |
| LF 冲突 | 9 → 10 | 0 → 0 |
| 概率变化样本 | 676 | 103 |
| 最大概率差的均值 | 0.018195 | 0.026385 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.23% | 34.23% |
| 全量 Macro-F1 | 42.30% | 48.40% |

验证集：修复 13 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 74b1b94935d287f65b515cc756f758178ebb3ae0133a650bbb64be4ea3c74590 | 9595dbeb75c951e4bdaf6b5e92570deb337452aeb7d6c5503881a2acca0f0f5c |
| results/lf_votes.csv | 30710fc9972b28e38a2ca71a477239aac76984177dad970c28a86c1c74ec83ad | 2b47c24a6c6e979b7f7ee533b571cccb6219f46d9bbc144304234836f8299e80 |
| Snorkel/weak_labels.csv | b4930468710a2f37c72fdd90d82ec6e7dab08d3d03fa9387799e08a6ed84900d | 4dd68d1580583e132ad4bd19978c78dd2ae8c2a7c48517daf65292d8a9538754 |

</details>
