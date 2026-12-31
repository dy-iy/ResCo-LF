# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 383 | 46 |
| LF 覆盖 | 127 → 466 | 14 → 57 |
| LF 新增 / 丢失覆盖 | 339 / 0 | 43 / 0 |
| 聚合输出 | 127 → 461 | 14 → 57 |
| 新增 / 丢失输出 | 338 / 4 | 43 / 0 |
| 预测变化样本 | 342 | 43 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 5 | 0 → 0 |
| 概率变化样本 | 342 | 43 |
| 最大概率差的均值 | 0.093801 | 0.082692 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 19.23% |
| 全量 Macro-F1 | 8.14% | 29.82% |

验证集：修复 39 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 228 | 30 |
| lf_new_nonsexist_appreciation_lex | 72 | 10 |
| lf_new_sexist_negative_opinion_women | 39 | 4 |
| lf_new_sexist_group_generalization | 12 | 1 |
| lf_new_nonsexist_womens_hashtag | 96 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e08f58c7661ac84c8809aa7800d0e49bd87913991daaf8bab644445e17f8724 | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f |
| simple_vote/weak_labels.csv | 2432f0b39029e2afc4f8ddc5d7c6eea6781b85d2b5465a136481caeedc8f0f27 | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc |

</details>
