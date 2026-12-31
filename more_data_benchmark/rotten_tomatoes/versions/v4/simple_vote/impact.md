# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 801 | 101 |
| LF 覆盖 | 3153 → 3227 | 381 → 396 |
| LF 新增 / 丢失覆盖 | 237 / 163 | 38 / 23 |
| 聚合输出 | 3067 → 3126 | 371 → 383 |
| 新增 / 丢失输出 | 267 / 208 | 42 / 30 |
| 预测变化样本 | 485 | 72 |
| 类别翻转 | 10 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 119 → 155 | 16 → 18 |
| 概率变化样本 | 505 | 75 |
| 最大概率差的均值 | 0.028982 | 0.033459 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.45% | 30.61% |
| 全量 Macro-F1 | 41.81% | 44.81% |

验证集：修复 41 · 退化 18 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 44 | 4 |
| lf_neg_dismiss_sentiment | 415 | 51 |
| lf_neg_triteness_lexicon | 294 | 36 |
| lf_neg_not_enough_quite | 95 | 13 |
| lf_pos_negation_flip | 23 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a3b4850d433ba9e9b6c26ff90c436a7eb866e25f1b6c0bf72eb8acfc44b15360 | 9282c65bfadf6ea56e3ebe094284f3da8f8bec7b80b10e6242a8d17c8f02ffb6 |
| results/lf_votes.csv | 9d50341b34e7b9ab64556bb985ec7d37c4a30efd91a214cfa4fdcfb148016f8c | 478dbed2191cac247f676acd4f03831c4efe902a0e688ff361d0d3e5ef32cdb0 |
| simple_vote/weak_labels.csv | fd33532a24391979880c6dca1cda2aee8e099c8a8bfdcb8fea3a91ecf6c85c7e | 217f6e4de6d00a3812dca51f3ba2b2f440be4a7efa8c4f04bff7bcc90ed5a093 |

</details>
