# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5519 | 719 |
| LF 覆盖 | 13715 → 14267 | 1686 → 1763 |
| LF 新增 / 丢失覆盖 | 562 / 10 | 77 / 0 |
| 聚合输出 | 13411 → 13901 | 1656 → 1732 |
| 新增 / 丢失输出 | 640 / 150 | 89 / 13 |
| 预测变化样本 | 825 | 108 |
| 类别翻转 | 35 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 569 → 771 | 70 → 92 |
| 概率变化样本 | 995 | 137 |
| 最大概率差的均值 | 0.020849 | 0.022742 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.40% | 60.80% |
| 全量 Macro-F1 | 69.80% | 71.55% |

验证集：修复 69 · 退化 9 · 新增误标 26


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
| simple_vote/metrics.json | 7a40ca6fd5eb3233669420da346c129031db6b21ebf47b0e1e64339efec8b639 | 20310bb9535f252b2a0ce6c256bcefa999738ee1a36249c018bfb6618f241c08 |
| results/lf_votes.csv | 0070790635d5275c8733addb8ff60d99143b1b00f7851a22fb3c95325ea9d7e2 | b79a04a0a37ca7666973c14a14c0d4f3b358c5dca3877f67587c4e903e61b5ad |
| simple_vote/weak_labels.csv | c7a4abd021942593f42d735a717c89f0166c4810e2ca43445766b77d39c83e2d | da038c1422f69c15e2bda7438b2d6fca8705b14df66a3ca751afdf589b11cea6 |

</details>
