# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 855 | 115 |
| LF 覆盖 | 3425 → 3637 | 426 → 463 |
| LF 新增 / 丢失覆盖 | 238 / 26 | 43 / 6 |
| 聚合输出 | 3333 → 3535 | 417 → 453 |
| 新增 / 丢失输出 | 262 / 60 | 45 / 9 |
| 预测变化样本 | 322 | 55 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 170 → 201 | 20 → 25 |
| 概率变化样本 | 352 | 60 |
| 最大概率差的均值 | 0.018838 | 0.026526 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.55% | 35.12% |
| 全量 Macro-F1 | 44.32% | 48.23% |

验证集：修复 42 · 退化 4 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 57 | 12 |
| lf_pos_effectiveness_lexicon | 451 | 57 |
| lf_pos_form_elegance | 74 | 17 |
| lf_neg_craft_lexicon_v4 | 243 | 32 |
| lf_neg_insufficient_pattern | 66 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d3a347de9ee14153ef912ab1612d523c30df0af5afa3bd6c0a8a52a8162c7508 | e252be2aebecd28db7db08258521b7e78f15c47d01b0acd5d704246e4b763e0f |
| results/lf_votes.csv | ea5a19e28459387c27446f165f69284ed4648980fb05051501f5859fe29a6585 | 7d22f1fc6befb1614f185b9d43d85417a7d13dbdc76890d39135b1d9f2cbfd3a |
| simple_vote/weak_labels.csv | 6a90211899dd51eb6cf1d8594c20d3ada6b09dae2e935fc287ca0132def2d564 | 5436ab9c10444e5c7278f07379fd925d6ab49840c46773646624be2224c9a61f |

</details>
