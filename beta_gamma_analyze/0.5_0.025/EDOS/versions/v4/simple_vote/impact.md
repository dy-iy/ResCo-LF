# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 572 | 92 |
| LF 覆盖 | 2384 → 1916 | 365 → 297 |
| LF 新增 / 丢失覆盖 | 11 / 479 | 5 / 73 |
| 聚合输出 | 2362 → 1898 | 362 → 294 |
| 新增 / 丢失输出 | 16 / 480 | 5 / 73 |
| 预测变化样本 | 496 | 78 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 19 | 3 → 3 |
| 概率变化样本 | 496 | 78 |
| 最大概率差的均值 | 0.017714 | 0.019500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.95% | 13.50% |
| 全量 Macro-F1 | 25.33% | 23.36% |

验证集：修复 3 · 退化 52 · 新增误标 2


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
| simple_vote/metrics.json | 671e49b9d8565772a400a9ae077c02a3508b9ff8c2f2985415cca9238ef7e759 | e5e3e3f5089ce0290afd9ebde5c368ccbe98795c2da8016aa841cf13234249f8 |
| results/lf_votes.csv | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 | 8b3a7a671b9506286134b5e194ebc09ce7bba29cd6afc03d051e34994e0049f1 |
| simple_vote/weak_labels.csv | 68835cbc2645570d9d1693617126f46310fd10371ea8de0fe9e2dff8f09cd043 | 2deaea4639ae49fdae9e38118b193da0c8ee02548d9a7b8f564cdceb705d8dd4 |

</details>
