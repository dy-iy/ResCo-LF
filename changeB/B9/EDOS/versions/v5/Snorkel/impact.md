# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 846 | 118 |
| LF 覆盖 | 3734 → 4169 | 560 → 611 |
| LF 新增 / 丢失覆盖 | 504 / 69 | 64 / 13 |
| 聚合输出 | 3734 → 4169 | 560 → 611 |
| 新增 / 丢失输出 | 504 / 69 | 64 / 13 |
| 预测变化样本 | 672 | 94 |
| 类别翻转 | 99 | 17 |
| 投票未变但聚合预测变化 | 49 | 11 |
| LF 冲突 | 34 → 44 | 6 → 6 |
| 概率变化样本 | 1909 | 293 |
| 最大概率差的均值 | 0.009344 | 0.009904 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 22.30% | 24.95% |
| 全量 Macro-F1 | 24.84% | 29.20% |

验证集：修复 58 · 退化 5 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 39 | 7 |
| lf_new_not_sexist_social_media | 93 | 16 |
| lf_new_sexist_sexual_derision | 99 | 17 |
| lf_new_sexist_dehumanizing_lexicon | 23 | 6 |
| lf_new_not_sexist_relationship_discussion | 500 | 56 |
| lf_new_sexist_generic_claims | 59 | 13 |
| lf_new_not_sexist_egalitarian_lexicon | 69 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7fcae16823ceb14f3011a189f6d4aae58e9326713d5930da4fb94fec344eb21b | d5ce7ac8109ed10f803325001328551ede65dd206db2a64552a7ab7bbe19c6ad |
| results/lf_votes.csv | 006451074ba9feef253e8f697cf9cc4b3c7bf550b9c6a4fedc8c4f769c2fe7e3 | 9601f175a4241cb84b253a1da0f62521571890ca6ed98e54fe1663ed14f38898 |
| Snorkel/weak_labels.csv | 915a39324db07a28989c6163734072e1d1a85b86363b3a253dbd99ca12ccbe1e | b1c1189bebd6998afec29088a6c464b87e79190f83c5169cd38cef3e1387b0fe |

</details>
