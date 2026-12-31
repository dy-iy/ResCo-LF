# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 6946 | 1003 |
| LF 覆盖 | 9918 → 10816 | 1458 → 1582 |
| LF 新增 / 丢失覆盖 | 898 / 0 | 124 / 0 |
| 聚合输出 | 9414 → 10289 | 1390 → 1511 |
| 新增 / 丢失输出 | 1141 / 266 | 159 / 38 |
| 预测变化样本 | 1420 | 200 |
| 类别翻转 | 13 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 810 → 1265 | 111 → 188 |
| 概率变化样本 | 1765 | 259 |
| 最大概率差的均值 | 0.053577 | 0.054390 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.68% | 78.74% |
| 全量 Macro-F1 | 76.10% | 81.41% |

验证集：修复 138 · 退化 27 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_room_condition_lexicon | 935 | 141 |
| lf_neg_value_disappointment | 642 | 105 |
| lf_positive_clean_location_comfort | 5506 | 786 |
| lf_neg_star_mismatch | 97 | 17 |
| lf_neg_tail_contrast_balance | 341 | 46 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 51d7a3fe94035f1f888f2aa3f6cca59f93f066b8554520ec915c43c461bea5a9 | d7ecefd18667857a00e63f3ba5fd24f402779e5d412a0f92b452c14ecae79be9 |
| results/lf_votes.csv | 61ddc05111fcbab624d5dbf22f5bc9e942a34f841c2925f204057104ed98397c | b458d1b17cb0a352a251c99244e67e8e4d9912b494f3e6c7ccd10164e838a0bc |
| simple_vote/weak_labels.csv | a4bb36fc7aff8527bcb6b37c535089182882300d1a0f34d1d89efc0ee8c9e2db | 66d808f17e9be3904a4470955989b1f45797a7df327c174e2527df0b300e3287 |

</details>
