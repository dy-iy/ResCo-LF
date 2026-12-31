# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 478 | 60 |
| LF 覆盖 | 877 → 1054 | 82 → 100 |
| LF 新增 / 丢失覆盖 | 177 / 0 | 18 / 0 |
| 聚合输出 | 877 → 1054 | 82 → 100 |
| 新增 / 丢失输出 | 177 / 0 | 18 / 0 |
| 预测变化样本 | 248 | 28 |
| 类别翻转 | 71 | 10 |
| 投票未变但聚合预测变化 | 67 | 10 |
| LF 冲突 | 23 → 26 | 1 → 1 |
| 概率变化样本 | 883 | 92 |
| 最大概率差的均值 | 0.102253 | 0.144991 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 80.00% |
| 全量 Macro-F1 | 70.35% | 86.65% |

验证集：修复 26 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_name_praise_ham | 334 | 44 |
| lf_spaced_domain_promo_spam | 20 | 6 |
| lf_subscribe_imperative_spam | 106 | 7 |
| lf_reflective_contrast_ham | 20 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d1a13c81965cc63869f1903285d5ff10b46b9906c473b8e548f773de87962063 | c475e90e36f379ea4c897f6e92d9fc05236d3ef6becaa49c82021b3838ded571 |
| results/lf_votes.csv | a2ad520d535e5dc421222c610d7684507819d2ae48f5c9d6c2d07b321fe8bcd2 | 461b9696a528fd08488479047cca0fa3991be22a08c4c97901fe4f70b3b15baa |
| Snorkel/weak_labels.csv | d496955b5886245530fed02c6113225b244c998557403e3e1340962d4970bf9b | b5d36f2de805892e926fe28864a39e88096d33ef307602d402229e5a2ccea00d |

</details>
