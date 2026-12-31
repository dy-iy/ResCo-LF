# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2418 | 351 |
| LF 覆盖 | 11240 → 10818 | 1622 → 1584 |
| LF 新增 / 丢失覆盖 | 164 / 586 | 35 / 73 |
| 聚合输出 | 11240 → 10818 | 1622 → 1584 |
| 新增 / 丢失输出 | 164 / 586 | 35 / 73 |
| 预测变化样本 | 1194 | 175 |
| 类别翻转 | 444 | 67 |
| 投票未变但聚合预测变化 | 81 | 14 |
| LF 冲突 | 571 → 661 | 82 → 98 |
| 概率变化样本 | 8773 | 1290 |
| 最大概率差的均值 | 0.045103 | 0.049579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 81.80% |
| 全量 Macro-F1 | 74.24% | 81.77% |

验证集：修复 80 · 退化 73 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommend_or_return | 103 | 16 |
| lf_pos_lexicon_net | 1277 | 185 |
| lf_neg_lexicon_tail | 424 | 82 |
| lf_neg_hygiene_quality | 797 | 111 |
| lf_neg_value_expectation | 466 | 67 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 2c29d8fd17368dae4aa0d75ee6ec25e91e4250dc049e319a096d3a540bcc6bba |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 670618dc63c31f9e3a35cd01fa48267b1b20237b46e1b4a253a73599897943f5 |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 0082ca26513ae623da8f7a9fc48ad3449dd04538c8dfa4b941adf47dcab7fb53 |

</details>
