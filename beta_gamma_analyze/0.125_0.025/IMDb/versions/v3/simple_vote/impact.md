# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10567 | 1328 |
| LF 覆盖 | 10345 → 13116 | 1293 → 1650 |
| LF 新增 / 丢失覆盖 | 2771 / 0 | 357 / 0 |
| 聚合输出 | 10066 → 12705 | 1251 → 1603 |
| 新增 / 丢失输出 | 2843 / 204 | 371 / 19 |
| 预测变化样本 | 3062 | 393 |
| 类别翻转 | 15 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 988 | 72 → 136 |
| 概率变化样本 | 3429 | 448 |
| 最大概率差的均值 | 0.077469 | 0.079110 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 55.48% |
| 全量 Macro-F1 | 57.56% | 66.84% |

验证集：修复 301 · 退化 5 · 新增误标 73


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_praise_ratio | 6153 | 739 |
| lf_neg_backhanded_praise | 1523 | 202 |
| lf_neg_lexicon_balance_v2 | 2254 | 292 |
| lf_neg_dismissal_phrases | 1134 | 149 |
| lf_pos_performance_praise | 3000 | 387 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | f9b84a71fa7da2da627ca0a6d8ac05c63e27eec6c2d03c2f0ca6c42642065b71 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 92727ce68c0281edfc141acbfdc3a387ce4f9d137d67f226b9d26090e7918c69 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 28dad8000688da360f469dfdb65899f06899053ba2d0afb47eecd978b30af4c3 |

</details>
