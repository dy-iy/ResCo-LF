# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 4109 | 577 |
| LF 覆盖 | 11240 → 10952 | 1622 → 1594 |
| LF 新增 / 丢失覆盖 | 162 / 450 | 38 / 66 |
| 聚合输出 | 11240 → 10952 | 1622 → 1594 |
| 新增 / 丢失输出 | 162 / 450 | 38 / 66 |
| 预测变化样本 | 968 | 159 |
| 类别翻转 | 356 | 55 |
| 投票未变但聚合预测变化 | 61 | 9 |
| LF 冲突 | 571 → 613 | 82 → 102 |
| 概率变化样本 | 8729 | 1284 |
| 最大概率差的均值 | 0.040802 | 0.047050 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 81.75% |
| 全量 Macro-F1 | 74.24% | 80.10% |

验证集：修复 70 · 退化 64 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 2620 | 350 |
| lf_pos_lexicon_net | 721 | 115 |
| lf_neg_lex_value_net | 414 | 63 |
| lf_neg_lex_room_condition_net | 537 | 83 |
| lf_neg_lex_service_attitude_net | 313 | 43 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | ad72f3848e991cd01a421b27c28a3c4d18d53b837a1a0824fe97e5d788c1b88e |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 00ab663daa4b30527697c32b3d0ac4830c59a76ffa841bc8502572ff5fa973ec |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 33132906dd6f84017500b89591de4c7f10d6554d36e4189e91bf547ec871e83e |

</details>
