# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 481 | 62 |
| LF 覆盖 | 2923 → 3045 | 356 → 372 |
| LF 新增 / 丢失覆盖 | 126 / 4 | 16 / 0 |
| 聚合输出 | 2923 → 3045 | 356 → 372 |
| 新增 / 丢失输出 | 126 / 4 | 16 / 0 |
| 预测变化样本 | 135 | 16 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 76 → 96 | 9 → 11 |
| 概率变化样本 | 2673 | 329 |
| 最大概率差的均值 | 0.015049 | 0.013506 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.14% | 28.08% |
| 全量 Macro-F1 | 40.08% | 40.90% |

验证集：修复 10 · 退化 0 · 新增误标 6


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
| Snorkel/metrics.json | f3488b6ea8f4f6f81255514dcbec9d1f5b40833065566d77c6432daa20ef722e | f217954a2c0773b4f11b871118d674a434541d1ba068174c11a90ac01984cc25 |
| results/lf_votes.csv | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 | b51d5b99d0fc8bae08482abf3271cb5d68bc8ee61794daabe0a9e774a7e145fe |
| Snorkel/weak_labels.csv | b3f06f68d49d103386cdb790505728efd8ff6e1e9ba9be88606c04ab549f7b32 | 7646d8df306651feabf2f0d02699cec9325f842ff53d181048b2f7447059d069 |

</details>
