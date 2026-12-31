# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 592 | 93 |
| LF 覆盖 | 3095 → 3363 | 453 → 504 |
| LF 新增 / 丢失覆盖 | 284 / 16 | 51 / 0 |
| 聚合输出 | 3072 → 3338 | 453 → 502 |
| 新增 / 丢失输出 | 290 / 24 | 51 / 2 |
| 预测变化样本 | 314 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 31 | 1 → 2 |
| 概率变化样本 | 314 | 53 |
| 最大概率差的均值 | 0.011071 | 0.013083 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.70% | 23.00% |
| 全量 Macro-F1 | 29.05% | 31.99% |

验证集：修复 46 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_supportive_lexicon | 120 | 15 |
| lf_not_sexist_family_neutral_lexicon | 259 | 38 |
| lf_sexist_manosphere_lexicon | 170 | 23 |
| lf_not_sexist_denial_or_challenge | 23 | 10 |
| lf_sexist_universal_generalization | 32 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c4eba88e63e721275e63544321bdffcf59b30c55dcaaa8d13d7925f985919cd | 2f7a4c2e7d14082ca2fcf417182d81648d55f38db94170352416c61851903efc |
| results/lf_votes.csv | 6ac9f650f5c5ac8e55396da4285086e3ab5051c44952493164a7f0868fdf5b66 | ad24b944d0025a7c8e0de0fbcf8399280e8b1edbd1e854d960c3ea05a7c0e415 |
| simple_vote/weak_labels.csv | d1ff4bfd6a1b00507ee8582834ac153ca361c66b4165895fc218f794f450bed9 | 3f760f3a1829b924d2c6b5ddc2ea213ce78bc3c29917bd0ea65433878cf8be47 |

</details>
