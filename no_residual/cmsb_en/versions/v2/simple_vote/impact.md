# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 243 | 30 |
| LF 覆盖 | 127 → 329 | 14 → 41 |
| LF 新增 / 丢失覆盖 | 202 / 0 | 27 / 0 |
| 聚合输出 | 127 → 327 | 14 → 41 |
| 新增 / 丢失输出 | 202 / 2 | 27 / 0 |
| 预测变化样本 | 204 | 27 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 2 | 0 → 0 |
| 概率变化样本 | 204 | 27 |
| 最大概率差的均值 | 0.055952 | 0.051923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 13.46% |
| 全量 Macro-F1 | 8.14% | 23.03% |

验证集：修复 24 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_praise_respect | 104 | 14 |
| lf_nonsexist_womens_day | 138 | 16 |
| lf_sexist_group_neg | 14 | 3 |
| lf_sexist_prescriptive_role | 13 | 2 |
| lf_sexist_dismiss_women_activity | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e08f58c7661ac84c8809aa7800d0e49bd87913991daaf8bab644445e17f8724 | fefc92f04e020f837cd0f07eca0761fa3d7b5a96bcdf21f6c536844973707829 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 242b027f9d32dfbebb8d6c5ec938d0f9a636921db24b0bae586b6a56e1cfcd68 |
| simple_vote/weak_labels.csv | 2432f0b39029e2afc4f8ddc5d7c6eea6781b85d2b5465a136481caeedc8f0f27 | fe22cc0c7c2e54923495fcf6020dc465db151f00223bdf7a7ccbf2ee7dbc4f8f |

</details>
