# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 11463 | 1409 |
| LF 覆盖 | 10345 → 13715 | 1293 → 1686 |
| LF 新增 / 丢失覆盖 | 3710 / 340 | 438 / 45 |
| 聚合输出 | 10046 → 13411 | 1248 → 1656 |
| 新增 / 丢失输出 | 3856 / 491 | 465 / 57 |
| 预测变化样本 | 4397 | 529 |
| 类别翻转 | 50 | 7 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 569 | 72 → 70 |
| 概率变化样本 | 4537 | 551 |
| 最大概率差的均值 | 0.109901 | 0.105870 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.60% | 58.40% |
| 全量 Macro-F1 | 57.56% | 69.80% |

验证集：修复 392 · 退化 22 · 新增误标 80


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 730 | 83 |
| lf_pos_net_tail | 944 | 117 |
| lf_pos_verdict_phrase | 159 | 20 |
| lf_neg_disappointed_balance | 4206 | 535 |
| lf_pos_impact_balance | 6554 | 773 |
| lf_neg_contrast_tail | 1248 | 174 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | abf25dcbdd8d1ae10c7d9621514e1f4bad9055e707374860a80b1ed1c9e3cb94 | 7a40ca6fd5eb3233669420da346c129031db6b21ebf47b0e1e64339efec8b639 |
| results/lf_votes.csv | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 | 0070790635d5275c8733addb8ff60d99143b1b00f7851a22fb3c95325ea9d7e2 |
| simple_vote/weak_labels.csv | 6f8d7e07d774e61ba2d37b11f028ddc620d2fa837491c5507caf584a06986e9e | c7a4abd021942593f42d735a717c89f0166c4810e2ca43445766b77d39c83e2d |

</details>
