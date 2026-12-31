# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1911 | 261 |
| LF 覆盖 | 2562 → 3413 | 294 → 424 |
| LF 新增 / 丢失覆盖 | 872 / 21 | 132 / 2 |
| 聚合输出 | 2529 → 3328 | 289 → 414 |
| 新增 / 丢失输出 | 874 / 75 | 134 / 9 |
| 预测变化样本 | 958 | 143 |
| 类别翻转 | 9 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 147 | 7 → 18 |
| 概率变化样本 | 992 | 150 |
| 最大概率差的均值 | 0.056990 | 0.068310 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 31.27% |
| 全量 Macro-F1 | 32.99% | 43.41% |

验证集：修复 105 · 退化 3 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 34 | 4 |
| lf_pos_craft_praise_balance | 665 | 87 |
| lf_neg_contrast_balance | 377 | 56 |
| lf_neg_contrast_clause_pattern | 257 | 32 |
| lf_pos_affect_recommend | 895 | 121 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae6dd431e1adf01548ec18a12b34751eedfad5015c420e510595f85a5bcd6967 | c177df55d0076e8073f9ea3aff0fd7a361d1bb73db1bf8d9bef93f9fca7d8a4d |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 6e0b5d9f4097f3654553a1d18dc3cf8dcbbf786b0567261ba1c67608527fd024 |
| simple_vote/weak_labels.csv | 66d05b3f8419938619299ef3e28c8d75f5d46bcba874efb1e4dbc2fcd4ac6d4e | e16b0497c91247b355ec841ba2c1e59595abd1ae545c35d6589d9e9a54df2b8b |

</details>
