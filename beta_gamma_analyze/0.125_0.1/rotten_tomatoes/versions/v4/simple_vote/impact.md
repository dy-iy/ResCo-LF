# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 481 | 62 |
| LF 覆盖 | 2923 → 3045 | 356 → 372 |
| LF 新增 / 丢失覆盖 | 126 / 4 | 16 / 0 |
| 聚合输出 | 2863 → 2979 | 350 → 364 |
| 新增 / 丢失输出 | 140 / 24 | 17 / 3 |
| 预测变化样本 | 166 | 20 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 76 → 96 | 9 → 11 |
| 概率变化样本 | 177 | 21 |
| 最大概率差的均值 | 0.009706 | 0.008842 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.04% | 28.08% |
| 全量 Macro-F1 | 40.09% | 41.27% |

验证集：修复 14 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 24 | 6 |
| lf_pos_genre_fun_thrill | 112 | 19 |
| lf_neg_disappointed_expectation | 118 | 17 |
| lf_neg_derivative_flat | 58 | 6 |
| lf_pos_weighted_discourse_net | 199 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a5ad724a001e9a16b241b28e3c5f6aa807dfe2d6bce15ee9a148afb7073307df | 6d99d22107f91c328aa948c7be91f43deff2c67297b499c128ef01f57557a675 |
| results/lf_votes.csv | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 | b51d5b99d0fc8bae08482abf3271cb5d68bc8ee61794daabe0a9e774a7e145fe |
| simple_vote/weak_labels.csv | 7ff67854b7ef2c2689fcaac5c210f4008028365f811a2aa464d976ddb7d12f45 | 58c82d3286a6ac403c3704c6701fde6def4a6fa984b645eb446d2c77c5eec1d1 |

</details>
