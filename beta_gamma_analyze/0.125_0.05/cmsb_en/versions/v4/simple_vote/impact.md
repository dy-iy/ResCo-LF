# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 95 | 18 |
| LF 覆盖 | 616 → 637 | 82 → 89 |
| LF 新增 / 丢失覆盖 | 44 / 23 | 12 / 5 |
| 聚合输出 | 608 → 631 | 82 → 89 |
| 新增 / 丢失输出 | 46 / 23 | 12 / 5 |
| 预测变化样本 | 69 | 17 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 7 | 0 → 0 |
| 概率变化样本 | 70 | 17 |
| 最大概率差的均值 | 0.018971 | 0.032692 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.23% | 32.69% |
| 全量 Macro-F1 | 43.38% | 48.10% |

验证集：修复 10 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_hashtag | 25 | 3 |
| lf_new_sexist_female_preference_rejection | 34 | 7 |
| lf_new_sexist_female_incompetence | 12 | 2 |
| lf_new_nonsexist_like_man_quote | 24 | 4 |
| lf_sexist_disclaimer | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eac1d5659e72b6464241a536426f695adc2439ec06c4eec902004efb9aa97fef | 234d85e344994806748489b1f1cdd603f3543990b50c1e01ebe087fe8ef3746d |
| results/lf_votes.csv | a9cbda5fca1e09c9897b9159b70e6723041eb81b4d272b7560cfcf8beb98df36 | 1821c1c568f413b0539b6cacb318ef1c178e284039c34dea5c9b42ad6f6f0ec5 |
| simple_vote/weak_labels.csv | 14619f7aec693622cb3753307952977e89941264e95885e84c00dd3c9907931a | 21421421d9d9837695468935113a84bd1fa0bf7c918d543b824628c16008582a |

</details>
