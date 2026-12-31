# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9092 | 1183 |
| LF 覆盖 | 18868 → 20602 | 2488 → 2696 |
| LF 新增 / 丢失覆盖 | 1770 / 36 | 215 / 7 |
| 聚合输出 | 18868 → 20602 | 2488 → 2696 |
| 新增 / 丢失输出 | 1770 / 36 | 215 / 7 |
| 预测变化样本 | 2182 | 283 |
| 类别翻转 | 376 | 61 |
| 投票未变但聚合预测变化 | 65 | 10 |
| LF 冲突 | 1038 → 1338 | 132 → 180 |
| 概率变化样本 | 16401 | 2079 |
| 最大概率差的均值 | 0.059720 | 0.063218 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.61% | 63.24% |
| 全量 Macro-F1 | 70.52% | 73.61% |

验证集：修复 216 · 退化 40 · 新增误标 60


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 87 | 10 |
| lf_neg_dismissal_pattern | 154 | 23 |
| lf_pos_food_quality_balance | 4508 | 609 |
| lf_neg_mediocre_balance | 1626 | 213 |
| lf_neg_final_verdict_lex | 1490 | 179 |
| lf_neg_attitude_clean_pattern | 1398 | 150 |
| lf_pos_exclaim_enthusiasm | 2646 | 395 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b15d8b604a5b2ed577ff1ba55b959aa2af61a3bd1deefa75d01e2b608ce17ac1 | fa6790b540e5bdf5a60ce1595d3f4c68405acd03506333f4631765848923db45 |
| results/lf_votes.csv | bd051c8f44af3b9699e5fd206a056b42a0636e7378c0ba30d283412febc17def | 57978f5fba07af2bfc90f173b73b92d0d3812350f03dee3d6ed79cd346d1fef1 |
| Snorkel/weak_labels.csv | 9f7088030696e9b3d44e2cf206b7d8510ed99b88763407a142db64dbeafcfec7 | 65128baeaf767903801248b3b3b667b7b9091f7d277904f1d1b67a187d80e699 |

</details>
