# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1505 | 249 |
| LF 覆盖 | 10960 → 11058 | 1619 → 1633 |
| LF 新增 / 丢失覆盖 | 126 / 28 | 22 / 8 |
| 聚合输出 | 10960 → 11058 | 1619 → 1633 |
| 新增 / 丢失输出 | 126 / 28 | 22 / 8 |
| 预测变化样本 | 306 | 56 |
| 类别翻转 | 152 | 26 |
| 投票未变但聚合预测变化 | 51 | 6 |
| LF 冲突 | 902 → 1010 | 130 → 147 |
| 概率变化样本 | 10081 | 1489 |
| 最大概率差的均值 | 0.029216 | 0.033321 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.51% | 82.35% |
| 全量 Macro-F1 | 82.39% | 82.38% |

验证集：修复 18 · 退化 21 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 12 | 8 |
| lf_neg_conclusion_verdict | 232 | 30 |
| lf_neg_food_buffet | 109 | 30 |
| lf_neg_booking_problem | 205 | 44 |
| lf_neg_theft_unsafe_structural | 215 | 31 |
| lf_neg_lexicon_balance_net | 767 | 121 |
| lf_neg_expectation_gap_lex | 296 | 46 |
| lf_neg_property_condition_lex | 294 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dd66b90ff37809b1fd2b9d6013d2a8ee4a088d24a4fa62f211fce8bba6880964 | 0727bb0d527ce3e9380ea42a99cf7ea580827d30b35f4bebe632e0df9680989c |
| results/lf_votes.csv | 62228c596bed516a90f3ea55d49460442ed773ef35cd223ce10d1ff0103687c9 | 37d16652e17cb6f1b2475c7e04d665b142dbc818c745e525279af7dfc64c3f60 |
| Snorkel/weak_labels.csv | cee4a560931362273702de105238d008cd991fc021ba70ee5a06f3f3d7465a5f | f21209c76eb08f0179c99e31459f4e0e6ff7ff26794d2d5da93ed4db2965f170 |

</details>
