# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2024 | 304 |
| LF 覆盖 | 11240 → 11290 | 1622 → 1649 |
| LF 新增 / 丢失覆盖 | 311 / 261 | 56 / 29 |
| 聚合输出 | 11240 → 11290 | 1622 → 1649 |
| 新增 / 丢失输出 | 311 / 261 | 56 / 29 |
| 预测变化样本 | 987 | 152 |
| 类别翻转 | 415 | 67 |
| 投票未变但聚合预测变化 | 73 | 10 |
| LF 冲突 | 571 → 891 | 82 → 142 |
| 概率变化样本 | 8812 | 1295 |
| 最大概率差的均值 | 0.048753 | 0.050803 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 84.26% |
| 全量 Macro-F1 | 74.24% | 82.46% |

验证集：修复 90 · 退化 38 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 591 | 96 |
| lf_neg_service_value_balance | 601 | 79 |
| lf_neg_late_turn_balance | 601 | 79 |
| lf_neg_expectation_gap_pattern | 594 | 107 |
| lf_neg_room_defect_balance | 520 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 4229ddab55cedcd2104571f2815ea765d039a7fc21d6df8a76b89b8f6f5d5920 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | ef563ea3a7de5fc953abecc6733704fc5d471757ddc200d986c745682e8c09f4 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 2d58b5d2a4a8cda1bad90a631500429ab8178ce7879559597f3204483a456b07 |

</details>
