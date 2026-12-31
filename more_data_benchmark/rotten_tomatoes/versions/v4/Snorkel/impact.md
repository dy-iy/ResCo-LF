# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 801 | 101 |
| LF 覆盖 | 3153 → 3227 | 381 → 396 |
| LF 新增 / 丢失覆盖 | 237 / 163 | 38 / 23 |
| 聚合输出 | 3153 → 3227 | 381 → 396 |
| 新增 / 丢失输出 | 237 / 163 | 38 / 23 |
| 预测变化样本 | 473 | 71 |
| 类别翻转 | 73 | 10 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 119 → 155 | 16 → 18 |
| 概率变化样本 | 3100 | 387 |
| 最大概率差的均值 | 0.051482 | 0.054363 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.01% | 31.27% |
| 全量 Macro-F1 | 42.40% | 45.43% |

验证集：修复 43 · 退化 19 · 新增误标 5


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
| Snorkel/metrics.json | 92045d871bd177bf1b67e2b424ea3eaba217cbd292445074eea4979c54f67dc4 | 5f6fab34a786b6ead3c6c3157095f1e22455feb83db9872db16c755ca09d3e03 |
| results/lf_votes.csv | 9d50341b34e7b9ab64556bb985ec7d37c4a30efd91a214cfa4fdcfb148016f8c | 478dbed2191cac247f676acd4f03831c4efe902a0e688ff361d0d3e5ef32cdb0 |
| Snorkel/weak_labels.csv | 03cd5aea1dde12360e85f206996bbd0d20a22881db585631da42e9743c7a1266 | cd6fe16aed39ad99a0c030a1d9436a91d255e4b3f616dbc8d85db62d32422112 |

</details>
