# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2385 | 353 |
| LF 覆盖 | 11240 → 11003 | 1622 → 1607 |
| LF 新增 / 丢失覆盖 | 238 / 475 | 49 / 64 |
| 聚合输出 | 11240 → 11003 | 1622 → 1607 |
| 新增 / 丢失输出 | 238 / 475 | 49 / 64 |
| 预测变化样本 | 1086 | 174 |
| 类别翻转 | 373 | 61 |
| 投票未变但聚合预测变化 | 72 | 11 |
| LF 冲突 | 571 → 672 | 82 → 113 |
| 概率变化样本 | 8776 | 1289 |
| 最大概率差的均值 | 0.042796 | 0.046877 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 82.19% |
| 全量 Macro-F1 | 74.24% | 80.71% |

验证集：修复 77 · 退化 63 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 424 | 53 |
| lf_pos_lexicon_net | 939 | 136 |
| lf_neg_room_comfort_lb | 591 | 90 |
| lf_neg_staff_attitude_lb | 448 | 58 |
| lf_neg_value_star_rating | 497 | 84 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 1c1802c971bd8d1cdcbde0e784e3183c7802c6b85558db5d014e52275073684c |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 7de9a48b54d0f2594f7d81313b9f5be37db83a3c72b17610c66b2553f2d1ecfc |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 6650170fac2e940a9e491d9aa6f439e0529857b8c1410ce4e7835ce16d7f962f |

</details>
