# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5519 | 719 |
| LF 覆盖 | 13715 → 14267 | 1686 → 1763 |
| LF 新增 / 丢失覆盖 | 562 / 10 | 77 / 0 |
| 聚合输出 | 13715 → 14267 | 1686 → 1763 |
| 新增 / 丢失输出 | 562 / 10 | 77 / 0 |
| 预测变化样本 | 777 | 109 |
| 类别翻转 | 205 | 32 |
| 投票未变但聚合预测变化 | 44 | 6 |
| LF 冲突 | 569 → 771 | 70 → 92 |
| 概率变化样本 | 10399 | 1255 |
| 最大概率差的均值 | 0.039787 | 0.042814 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.40% | 61.32% |
| 全量 Macro-F1 | 70.61% | 71.76% |

验证集：修复 67 · 退化 19 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_strong_review | 322 | 34 |
| lf_neg_negation_aware_lexicon | 3382 | 457 |
| lf_pos_performance_humor_lexicon | 1730 | 214 |
| lf_neg_quality_lexicon_balance | 2339 | 309 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d446aba536ef9cb2540433c81dbfc0a3ca2f8325d79856eabf4546b86d64f3b0 | c958d228be751f85fdfb5cb823447cdd1410f5c956c3d931696cdca3760b25f4 |
| results/lf_votes.csv | 0070790635d5275c8733addb8ff60d99143b1b00f7851a22fb3c95325ea9d7e2 | b79a04a0a37ca7666973c14a14c0d4f3b358c5dca3877f67587c4e903e61b5ad |
| Snorkel/weak_labels.csv | 450b186a87b1608fee69a58cf5788e9023f2808b0fcb509d9ec8ecbfe09fd6e6 | 1e9a1972887e5c08f263a8105881296ad5f6f4e2272037080044d313ce55aff9 |

</details>
