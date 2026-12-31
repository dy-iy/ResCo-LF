# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 836 | 105 |
| LF 覆盖 | 2532 → 2551 | 291 → 293 |
| LF 新增 / 丢失覆盖 | 250 / 231 | 35 / 33 |
| 聚合输出 | 2508 → 2521 | 287 → 291 |
| 新增 / 丢失输出 | 256 / 243 | 38 / 34 |
| 预测变化样本 | 511 | 73 |
| 类别翻转 | 12 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 31 → 43 | 5 → 4 |
| 概率变化样本 | 522 | 74 |
| 最大概率差的均值 | 0.030990 | 0.034429 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 23.38% |
| 全量 Macro-F1 | 32.99% | 35.91% |

验证集：修复 35 · 退化 17 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 294 | 41 |
| lf_pos_acclaim_pattern | 42 | 7 |
| lf_pos_craft_lexicon | 236 | 32 |
| lf_pos_watchable_praise | 123 | 17 |
| lf_neg_net_lexicon_weighted | 68 | 7 |
| lf_neg_quality_negation | 112 | 13 |
| lf_neg_dismissive_verdict | 29 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 218bdbddc266b917f4157328e1c7b54857fa79558d4642ae7be00e09a6f22e6c | cb429b4198789164f0feddc9d6dde702de9e789021d5a24d63940b5a6e766047 |
| results/lf_votes.csv | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d | 139fcc3dc8d5ef54ff10a9571c4ce5acd01240330a5347f65cc24f215acd5dcf |
| simple_vote/weak_labels.csv | d328eaf5e229b39b76a97c27c6167c25c192447f84fa10583ae7865e385d3e9b | ba7b70dd6432e2622bac3315b731d2084444e0d11bf5de17f78844ce1308cf4b |

</details>
