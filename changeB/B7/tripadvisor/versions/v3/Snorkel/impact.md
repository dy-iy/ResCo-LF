# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 4872 | 698 |
| LF 覆盖 | 11240 → 11124 | 1622 → 1624 |
| LF 新增 / 丢失覆盖 | 295 / 411 | 58 / 56 |
| 聚合输出 | 11240 → 11124 | 1622 → 1624 |
| 新增 / 丢失输出 | 295 / 411 | 58 / 56 |
| 预测变化样本 | 1090 | 174 |
| 类别翻转 | 384 | 60 |
| 投票未变但聚合预测变化 | 60 | 8 |
| LF 冲突 | 571 → 1248 | 82 → 186 |
| 概率变化样本 | 8992 | 1319 |
| 最大概率差的均值 | 0.049470 | 0.052437 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 81.86% |
| 全量 Macro-F1 | 74.24% | 78.77% |

验证集：修复 74 · 退化 66 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 2620 | 350 |
| lf_positive_recommend_or_return | 44 | 5 |
| lf_pos_lexicon_net | 707 | 116 |
| lf_neg_value_disappointment | 1124 | 175 |
| lf_neg_service_checkin_lex | 282 | 39 |
| lf_neg_star_quality_pattern | 130 | 25 |
| lf_neg_room_hygiene_lex | 875 | 128 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | f1abe9f26f1789f0923e423e7f9b394869b79bea084578f23f66f9cf96673a48 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b7ee2b78f7407edd833af2e893cdcdf6c1d74a0dccedda4b0c7aafd3ca959771 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 56a17927fce9da27d6ffe40fa772003fa6193e4d4417cfa83fddeb3c941a679b |

</details>
