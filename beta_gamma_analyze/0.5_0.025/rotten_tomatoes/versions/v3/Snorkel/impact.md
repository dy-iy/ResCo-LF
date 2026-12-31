# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1911 | 261 |
| LF 覆盖 | 2562 → 3413 | 294 → 424 |
| LF 新增 / 丢失覆盖 | 872 / 21 | 132 / 2 |
| 聚合输出 | 2562 → 3413 | 294 → 424 |
| 新增 / 丢失输出 | 872 / 21 | 132 / 2 |
| 预测变化样本 | 925 | 136 |
| 类别翻转 | 32 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 40 → 147 | 7 → 18 |
| 概率变化样本 | 3344 | 417 |
| 最大概率差的均值 | 0.060320 | 0.066332 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.97% | 31.46% |
| 全量 Macro-F1 | 33.29% | 43.33% |

验证集：修复 103 · 退化 2 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 34 | 4 |
| lf_pos_craft_praise_balance | 665 | 87 |
| lf_neg_contrast_balance | 377 | 56 |
| lf_neg_contrast_clause_pattern | 257 | 32 |
| lf_pos_affect_recommend | 895 | 121 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b9e5caa8f6541464c6de813850e842c8569b0333e8c54a063dbe2fc7f8e8436c | 26f9d11f258242d8671c5cc6556bde695ac350ff5f77d4268fe36c4b055785b3 |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 6e0b5d9f4097f3654553a1d18dc3cf8dcbbf786b0567261ba1c67608527fd024 |
| Snorkel/weak_labels.csv | b376075691bfd2496c0853839870af97de32969f71656f48f89398f6afc56fdb | a8cfd0f4f332c9aece1a4c67d83be4258861a9e29f36f877764af70b2e4fe9cd |

</details>
