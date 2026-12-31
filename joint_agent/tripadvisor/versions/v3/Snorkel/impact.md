# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 6946 | 1003 |
| LF 覆盖 | 9918 → 10816 | 1458 → 1582 |
| LF 新增 / 丢失覆盖 | 898 / 0 | 124 / 0 |
| 聚合输出 | 9918 → 10816 | 1458 → 1582 |
| 新增 / 丢失输出 | 898 / 0 | 124 / 0 |
| 预测变化样本 | 1084 | 157 |
| 类别翻转 | 186 | 33 |
| 投票未变但聚合预测变化 | 7 | 0 |
| LF 冲突 | 810 → 1265 | 111 → 188 |
| 概率变化样本 | 8596 | 1240 |
| 最大概率差的均值 | 0.043314 | 0.047661 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.36% | 81.20% |
| 全量 Macro-F1 | 77.14% | 81.28% |

验证集：修复 126 · 退化 19 · 新增误标 31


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
| Snorkel/metrics.json | d4343fc2b4f9374df7a6136ad700c95dbf2f6251196c1d3e3bd2834b996eb21e | 2d5ecf1a15ec841a8d6ef4571b80ea87f82b32aa3eef310a2a375d93cf8a41d3 |
| results/lf_votes.csv | 61ddc05111fcbab624d5dbf22f5bc9e942a34f841c2925f204057104ed98397c | b458d1b17cb0a352a251c99244e67e8e4d9912b494f3e6c7ccd10164e838a0bc |
| Snorkel/weak_labels.csv | c10cdcec3667ba605bd12ad41568bb7d25c64daa1f2254900e4138385dbfb036 | ad8b09672b7aa780446b60038d8199ad9a2a652e75cfcae25501a1d9849d2dbf |

</details>
