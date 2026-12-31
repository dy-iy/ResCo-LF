# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1025 | 136 |
| LF 覆盖 | 3258 → 3479 | 403 → 445 |
| LF 新增 / 丢失覆盖 | 225 / 4 | 42 / 0 |
| 聚合输出 | 3258 → 3479 | 403 → 445 |
| 新增 / 丢失输出 | 225 / 4 | 42 / 0 |
| 预测变化样本 | 281 | 47 |
| 类别翻转 | 52 | 5 |
| 投票未变但聚合预测变化 | 19 | 3 |
| LF 冲突 | 157 → 178 | 18 → 17 |
| 概率变化样本 | 3130 | 402 |
| 最大概率差的均值 | 0.035096 | 0.039421 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.42% | 34.27% |
| 全量 Macro-F1 | 43.21% | 47.71% |

验证集：修复 42 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_acclaim_pattern | 18 | 6 |
| lf_pos_warm_endorsement_lexicon | 625 | 75 |
| lf_neg_lexicon_tail_v2 | 350 | 45 |
| lf_neg_sarcastic_backhanded | 7 | 9 |
| lf_neg_explicit_pan_phrase | 60 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6b9fd1d2f89b7a69ca62591efa847ef401c8f6d322290e26dfc5df2c3e74f89b | 914b8e386041d2194182dda43b78e66be71f5d7919f3f8c85ae53cf92e3fd7ac |
| results/lf_votes.csv | f1bfdd2fe09c4151f8a4c630fff21f28599683d9ad99e20582a6e457b4018fd7 | 56408de344cb0a7d58f4af74dd29adc96cda1485288f8d3fa5c4fd1a1e714635 |
| Snorkel/weak_labels.csv | 9309e6feb164b4569e8e110c9e66150dc17a88790fb6e0a596efab08d8b9c74a | c15cb1d9730b23adff8fb84a120de6ceb232eb9267488cce5b3b5db3b1d9c858 |

</details>
