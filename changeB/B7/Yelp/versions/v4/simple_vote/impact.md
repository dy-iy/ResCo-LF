# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9092 | 1183 |
| LF 覆盖 | 18868 → 20602 | 2488 → 2696 |
| LF 新增 / 丢失覆盖 | 1770 / 36 | 215 / 7 |
| 聚合输出 | 18319 → 20010 | 2417 → 2619 |
| 新增 / 丢失输出 | 1944 / 253 | 245 / 43 |
| 预测变化样本 | 2258 | 300 |
| 类别翻转 | 61 | 12 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1038 → 1338 | 132 → 180 |
| 概率变化样本 | 2570 | 337 |
| 最大概率差的均值 | 0.036978 | 0.039261 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.92% | 62.89% |
| 全量 Macro-F1 | 70.52% | 74.16% |

验证集：修复 219 · 退化 30 · 新增误标 38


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
| simple_vote/metrics.json | 9317aad7dee8e7117f639a3c074c9b794080285f407cd0c1fa9a4bf90c994d9a | 45c1a32ed238a3763dd1a717adbadfdcd82d0762525c1b51abc3577f3db50729 |
| results/lf_votes.csv | bd051c8f44af3b9699e5fd206a056b42a0636e7378c0ba30d283412febc17def | 57978f5fba07af2bfc90f173b73b92d0d3812350f03dee3d6ed79cd346d1fef1 |
| simple_vote/weak_labels.csv | 43ad5f86b140745a4fec1bf4f7688f492f6f3b00f1b706a7281deb3e305f85ac | bab6dd5c4cf7c881aa2e30ebdb221a9f1c070ab10f509e5dd4244c3a92f49e0e |

</details>
