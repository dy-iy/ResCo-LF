# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 11463 | 1409 |
| LF 覆盖 | 10345 → 13715 | 1293 → 1686 |
| LF 新增 / 丢失覆盖 | 3710 / 340 | 438 / 45 |
| 聚合输出 | 10345 → 13715 | 1293 → 1686 |
| 新增 / 丢失输出 | 3710 / 340 | 438 / 45 |
| 预测变化样本 | 4221 | 504 |
| 类别翻转 | 171 | 21 |
| 投票未变但聚合预测变化 | 3 | 1 |
| LF 冲突 | 487 → 569 | 72 → 70 |
| 概率变化样本 | 12811 | 1566 |
| 最大概率差的均值 | 0.122768 | 0.118514 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.72% | 59.40% |
| 全量 Macro-F1 | 58.52% | 70.61% |

验证集：修复 387 · 退化 20 · 新增误标 72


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
| Snorkel/metrics.json | 0fe487b1b43053eac961c450ec0b693ddd3440ab8fe3535061178174dfd7932e | d446aba536ef9cb2540433c81dbfc0a3ca2f8325d79856eabf4546b86d64f3b0 |
| results/lf_votes.csv | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 | 0070790635d5275c8733addb8ff60d99143b1b00f7851a22fb3c95325ea9d7e2 |
| Snorkel/weak_labels.csv | ae5b121bee7a11a0a194c761f3a9fd36b249d574102ec65b09db4c353e50436a | 450b186a87b1608fee69a58cf5788e9023f2808b0fcb509d9ec8ecbfe09fd6e6 |

</details>
