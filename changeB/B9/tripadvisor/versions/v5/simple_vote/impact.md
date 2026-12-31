# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1505 | 249 |
| LF 覆盖 | 10960 → 11058 | 1619 → 1633 |
| LF 新增 / 丢失覆盖 | 126 / 28 | 22 / 8 |
| 聚合输出 | 10416 → 10467 | 1536 → 1541 |
| 新增 / 丢失输出 | 232 / 181 | 42 / 37 |
| 预测变化样本 | 416 | 81 |
| 类别翻转 | 3 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 902 → 1010 | 130 → 147 |
| 概率变化样本 | 531 | 100 |
| 最大概率差的均值 | 0.016032 | 0.022221 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.85% | 79.13% |
| 全量 Macro-F1 | 81.60% | 83.07% |

验证集：修复 31 · 退化 26 · 新增误标 13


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
| simple_vote/metrics.json | b4d1a98a8c5a043247e2ab7894047c2facdf594ba10c1b26528fa1b5c35af1a2 | 4c3b8f722bd52ff0504675aacce632b37bc299cccf6d129ea360e04295bbbaa3 |
| results/lf_votes.csv | 62228c596bed516a90f3ea55d49460442ed773ef35cd223ce10d1ff0103687c9 | 37d16652e17cb6f1b2475c7e04d665b142dbc818c745e525279af7dfc64c3f60 |
| simple_vote/weak_labels.csv | 1838207f6c5cbcdc77c88210819411456712a222759f5f60c25af248b4ff5760 | ec71813724ed80af0f0757025fa34d95b84eb7c608f54609f35ba3adf225ab75 |

</details>
