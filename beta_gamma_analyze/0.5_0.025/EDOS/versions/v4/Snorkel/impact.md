# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 572 | 92 |
| LF 覆盖 | 2384 → 1916 | 365 → 297 |
| LF 新增 / 丢失覆盖 | 11 / 479 | 5 / 73 |
| 聚合输出 | 2384 → 1916 | 365 → 297 |
| 新增 / 丢失输出 | 11 / 479 | 5 / 73 |
| 预测变化样本 | 501 | 80 |
| 类别翻转 | 11 | 2 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 23 → 19 | 3 → 3 |
| 概率变化样本 | 2340 | 357 |
| 最大概率差的均值 | 0.007368 | 0.008053 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.85% | 11.35% |
| 全量 Macro-F1 | 15.69% | 13.46% |

验证集：修复 3 · 退化 53 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 1 | 4 |
| lf_new_not_sexist_dating_advice | 550 | 83 |
| lf_new_sexist_female_trait_ascription | 13 | 2 |
| lf_new_sexist_transactional_stereotype | 9 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e89b6799e6ac03836f567cb1dd874ef18ca701d06b2a386f89ad8c92bc3e209 | 4481faebebe9a1e403f6157a7c70a7a9583c6664ea16046de6c6c0ec521765fb |
| results/lf_votes.csv | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 | 8b3a7a671b9506286134b5e194ebc09ce7bba29cd6afc03d051e34994e0049f1 |
| Snorkel/weak_labels.csv | 70cd10b04dd5eb7bc039b37e29fe83382ce1a84b1b80096fc1d5ce5172f46aa7 | b78a18a7de26ad5aab844f2979e36e08340cfa03938a5a5c371e66e368a134a5 |

</details>
