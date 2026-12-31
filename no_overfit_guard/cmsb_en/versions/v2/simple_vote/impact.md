# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 387 | 53 |
| LF 覆盖 | 127 → 474 | 14 → 64 |
| LF 新增 / 丢失覆盖 | 347 / 0 | 50 / 0 |
| 聚合输出 | 127 → 465 | 14 → 64 |
| 新增 / 丢失输出 | 345 / 7 | 50 / 0 |
| 预测变化样本 | 352 | 50 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 9 | 0 → 0 |
| 概率变化样本 | 352 | 50 |
| 最大概率差的均值 | 0.096544 | 0.096154 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 20.38% |
| 全量 Macro-F1 | 8.14% | 31.75% |

验证集：修复 42 · 退化 0 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_link_gender_topic | 182 | 24 |
| lf_sexist_group_negative | 48 | 6 |
| lf_nonsexist_women_appreciation | 141 | 19 |
| lf_sexist_disdain_pattern | 21 | 6 |
| lf_nonsexist_individual_insult | 43 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e08f58c7661ac84c8809aa7800d0e49bd87913991daaf8bab644445e17f8724 | a11ee25935b4c542b71a062cf6cfc9697c156d73dbf82e75170debf750c5fd70 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | b04834826659a808f16b66d44f7ad039def4f2859bd32fd3409ebba6dba84863 |
| simple_vote/weak_labels.csv | 2432f0b39029e2afc4f8ddc5d7c6eea6781b85d2b5465a136481caeedc8f0f27 | 3bb302fd7ab949f0a03773ae730bc7d77c5d6073630d5101bdeb6ad38ad7fee5 |

</details>
