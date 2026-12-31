# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2409 | 358 |
| LF 覆盖 | 11240 → 11314 | 1622 → 1650 |
| LF 新增 / 丢失覆盖 | 286 / 212 | 58 / 30 |
| 聚合输出 | 11240 → 11314 | 1622 → 1650 |
| 新增 / 丢失输出 | 286 / 212 | 58 / 30 |
| 预测变化样本 | 1071 | 175 |
| 类别翻转 | 573 | 87 |
| 投票未变但聚合预测变化 | 54 | 10 |
| LF 冲突 | 571 → 1046 | 82 → 153 |
| 概率变化样本 | 8700 | 1284 |
| 最大概率差的均值 | 0.052172 | 0.057901 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 83.93% |
| 全量 Macro-F1 | 74.24% | 82.14% |

验证集：修复 99 · 退化 53 · 新增误标 46


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 784 | 119 |
| lf_neg_service_rude_failure | 943 | 141 |
| lf_neg_negated_praise | 860 | 128 |
| lf_neg_value_standard_complaint | 605 | 102 |
| lf_neg_lexicon_late_weight | 376 | 56 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 8cf73e35daa5bf3f2106b1c65958ad17c49d344e567089979eda851d63f40f2e |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 5e5db7bb6219ce39544f451ea27e34b815352015ec267d4dc1d694b726519115 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 66214baf61817896dbf14880e94d7e5307f0b404ec8d8ec3e3ed0c0ac7fee536 |

</details>
