# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 148 | 22 |
| LF 覆盖 | 466 → 554 | 57 → 71 |
| LF 新增 / 丢失覆盖 | 93 / 5 | 16 / 2 |
| 聚合输出 | 461 → 551 | 57 → 71 |
| 新增 / 丢失输出 | 97 / 7 | 16 / 2 |
| 预测变化样本 | 105 | 18 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 5 | 0 → 0 |
| 概率变化样本 | 106 | 18 |
| 最大概率差的均值 | 0.029073 | 0.034615 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 24.62% |
| 全量 Macro-F1 | 29.82% | 37.94% |

验证集：修复 14 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 9 | 2 |
| lf_new_sexist_competence_dismissal | 82 | 6 |
| lf_new_sexist_role_prescription | 5 | 4 |
| lf_new_sexist_attitude_lexicon | 28 | 6 |
| lf_new_nonsexist_hashtag_named_rant | 34 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | cb0f4e53830b6d06338726274ef3a1b98b66e4fee4a99cda2ac514f584832c09 |
| results/lf_votes.csv | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f | 645743c400d0584813f2b97c744a7b485437939302a8585d1328e416cbed2c6f |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 9def825ee96cd92fd58e38548ff62a4e5e1a15e5b329b487dff9d6a9576a1a41 |

</details>
