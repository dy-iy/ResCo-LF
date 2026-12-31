# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 187 | 31 |
| LF 覆盖 | 466 → 616 | 57 → 82 |
| LF 新增 / 丢失覆盖 | 155 / 5 | 26 / 1 |
| 聚合输出 | 461 → 608 | 57 → 82 |
| 新增 / 丢失输出 | 156 / 9 | 26 / 1 |
| 预测变化样本 | 166 | 29 |
| 类别翻转 | 1 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 0 → 0 |
| 概率变化样本 | 166 | 29 |
| 最大概率差的均值 | 0.045621 | 0.059615 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 29.23% |
| 全量 Macro-F1 | 29.82% | 43.38% |

验证集：修复 26 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 6 | 3 |
| lf_new_sexist_firstperson_female_norm | 61 | 11 |
| lf_new_nonsexist_mkr_hashtag | 115 | 14 |
| lf_new_sexist_wife_home_role | 4 | 3 |
| lf_new_sexist_women_sports_exclusion | 6 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | eac1d5659e72b6464241a536426f695adc2439ec06c4eec902004efb9aa97fef |
| results/lf_votes.csv | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f | a9cbda5fca1e09c9897b9159b70e6723041eb81b4d272b7560cfcf8beb98df36 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 14619f7aec693622cb3753307952977e89941264e95885e84c00dd3c9907931a |

</details>
