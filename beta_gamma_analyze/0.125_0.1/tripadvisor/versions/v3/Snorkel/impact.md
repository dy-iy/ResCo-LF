# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2037 | 310 |
| LF 覆盖 | 11240 → 11261 | 1622 → 1638 |
| LF 新增 / 丢失覆盖 | 229 / 208 | 44 / 28 |
| 聚合输出 | 11240 → 11261 | 1622 → 1638 |
| 新增 / 丢失输出 | 229 / 208 | 44 / 28 |
| 预测变化样本 | 843 | 139 |
| 类别翻转 | 406 | 67 |
| 投票未变但聚合预测变化 | 62 | 7 |
| LF 冲突 | 571 → 628 | 82 → 83 |
| 概率变化样本 | 8897 | 1290 |
| 最大概率差的均值 | 0.045249 | 0.053977 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 84.04% |
| 全量 Macro-F1 | 74.24% | 83.13% |

验证集：修复 83 · 退化 35 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 331 | 41 |
| lf_positive_recommend_or_return | 207 | 32 |
| lf_pos_lexicon_net | 427 | 68 |
| lf_neg_contrast_lexicon | 1119 | 183 |
| lf_neg_room_sanitation | 579 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 7bca75dbbbe928aa654acb447053ab878661fc9e41ec799a323bb47b31d56b48 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 2b39d5b41d7b4ee6f84508fbf073e3e7ccf792526da1554322eab79878ab26a5 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 21928e5d65bf3757e024f3cd30f6dee36be6eaa4732b0ccd278cf10f471f00ed |

</details>
