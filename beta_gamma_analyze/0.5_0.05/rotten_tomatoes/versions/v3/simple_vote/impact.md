# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1178 | 157 |
| LF 覆盖 | 2562 → 3028 | 294 → 367 |
| LF 新增 / 丢失覆盖 | 466 / 0 | 73 / 0 |
| 聚合输出 | 2529 → 2956 | 289 → 360 |
| 新增 / 丢失输出 | 475 / 48 | 73 / 2 |
| 预测变化样本 | 523 | 76 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 102 | 7 → 12 |
| 概率变化样本 | 539 | 79 |
| 最大概率差的均值 | 0.030788 | 0.036541 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.89% |
| 全量 Macro-F1 | 32.99% | 40.55% |

验证集：修复 68 · 退化 2 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_artful_balance | 680 | 95 |
| lf_neg_hedged_diminish | 191 | 28 |
| lf_neg_tepid_balance | 241 | 28 |
| lf_pos_recommend_pattern | 60 | 10 |
| lf_neg_faint_praise | 67 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae6dd431e1adf01548ec18a12b34751eedfad5015c420e510595f85a5bcd6967 | f5bcc438b5e00d57fbb5d2e956bacf1ee51da4be3ec61c7f799b42979cee1b2d |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 35ff9ea0fdfdd69b5a3507c643e4288c39f0825329e8b09b3a4c4a6418dd3b12 |
| simple_vote/weak_labels.csv | 66d05b3f8419938619299ef3e28c8d75f5d46bcba874efb1e4dbc2fcd4ac6d4e | 18ab0f7b8775be4f48569e9f76403f84ff4f8353553433e9dd2d079ff879f464 |

</details>
