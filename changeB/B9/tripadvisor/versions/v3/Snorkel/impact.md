# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3708 | 548 |
| LF 覆盖 | 11240 → 11023 | 1622 → 1614 |
| LF 新增 / 丢失覆盖 | 239 / 456 | 51 / 59 |
| 聚合输出 | 11240 → 11023 | 1622 → 1614 |
| 新增 / 丢失输出 | 239 / 456 | 51 / 59 |
| 预测变化样本 | 1134 | 175 |
| 类别翻转 | 439 | 65 |
| 投票未变但聚合预测变化 | 59 | 9 |
| LF 冲突 | 571 → 827 | 82 → 126 |
| 概率变化样本 | 9635 | 1418 |
| 最大概率差的均值 | 0.046263 | 0.050602 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 82.73% |
| 全量 Macro-F1 | 74.24% | 81.56% |

验证集：修复 89 · 退化 65 · 新增误标 27


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 216 | 27 |
| lf_positive_recommend_or_return | 1549 | 229 |
| lf_pos_lexicon_net | 890 | 135 |
| lf_neg_service_attitude | 670 | 98 |
| lf_neg_value_mismatch | 261 | 49 |
| lf_neg_room_condition_net | 684 | 104 |
| lf_neg_lex_net_contrast | 186 | 43 |
| lf_neg_conclusion_verdict | 232 | 30 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 22aae32a43f8a7abf99b54048df3b4922eb1c473554b1c86e7712358eb687de2 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | e5b3c9428b9202891a2dad52594f41dee2857343707c9d19b8d14535b128c398 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 13d4d2055f36054bb753e4f2132b43aefc32316bd7166e086b8f66cef3636a1b |

</details>
