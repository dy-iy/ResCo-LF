# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 494 | 66 |
| LF 覆盖 | 3006 → 3185 | 363 → 393 |
| LF 新增 / 丢失覆盖 | 246 / 67 | 37 / 7 |
| 聚合输出 | 3006 → 3185 | 363 → 393 |
| 新增 / 丢失输出 | 246 / 67 | 37 / 7 |
| 预测变化样本 | 324 | 45 |
| 类别翻转 | 11 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 91 → 109 | 14 → 16 |
| 概率变化样本 | 2827 | 360 |
| 最大概率差的均值 | 0.021344 | 0.022556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.51% | 29.58% |
| 全量 Macro-F1 | 40.52% | 42.60% |

验证集：修复 25 · 退化 3 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 18 | 4 |
| lf_pos_lexicon_balance | 356 | 47 |
| lf_neg_no_fresh_idea | 53 | 8 |
| lf_pos_universal_endorsement | 74 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8bc4b9805a5bc72d707413629a36244142a725b2a09f61dd8036c90f8c9b54f8 | b12114943bfbd95dae772f5a0a6411439bd77b7800db4ed2fa2b3bb69c04f298 |
| results/lf_votes.csv | 537268da97529004a173f58d6abc02c57b582aace04161c5b84ba41aa16eeb61 | 3c7401004e0071d54c9c61571ba10143954455553414a3367179b034ed8840e5 |
| Snorkel/weak_labels.csv | cd1c67cfcd67947223bae57675bd6b65cc21b9ec57e0f314def9cac78a774551 | 72b1e6f5117f5e0c8a1e3ce0c12e6dd3db191a9d42d9a18355753337d83ed7af |

</details>
