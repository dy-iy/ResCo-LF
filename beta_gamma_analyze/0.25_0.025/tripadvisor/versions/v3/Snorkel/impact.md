# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3417 | 474 |
| LF 覆盖 | 11240 → 10901 | 1622 → 1584 |
| LF 新增 / 丢失覆盖 | 298 / 637 | 48 / 86 |
| 聚合输出 | 11240 → 10901 | 1622 → 1584 |
| 新增 / 丢失输出 | 298 / 637 | 48 / 86 |
| 预测变化样本 | 1355 | 197 |
| 类别翻转 | 420 | 63 |
| 投票未变但聚合预测变化 | 54 | 9 |
| LF 冲突 | 571 → 1324 | 82 → 175 |
| 概率变化样本 | 8783 | 1284 |
| 最大概率差的均值 | 0.051011 | 0.052761 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 80.22% |
| 全量 Macro-F1 | 74.24% | 79.91% |

验证集：修复 70 · 退化 92 · 新增误标 41


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 1474 | 210 |
| lf_neg_not_quality_explicit | 1200 | 171 |
| lf_neg_rude_service_lex | 678 | 90 |
| lf_neg_sanitary_filth_lex | 714 | 100 |
| lf_neg_value_starrating_pattern | 405 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 29dd528380442aa3b8cf25e1ba3a1d7bebe37bdff43591a3cad904a4f8c63d9c |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b4ea33aedefa700fbdd97aa813ab5be348586a376480a748ac6b97279f4c4dce |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 9c377211530143467e2438f1446f41e22f0571675b265b96751d520b951b4a7b |

</details>
