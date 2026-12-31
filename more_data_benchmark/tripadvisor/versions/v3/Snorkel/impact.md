# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3091 | 459 |
| LF 覆盖 | 11240 → 10749 | 1622 → 1566 |
| LF 新增 / 丢失覆盖 | 195 / 686 | 36 / 92 |
| 聚合输出 | 11240 → 10749 | 1622 → 1566 |
| 新增 / 丢失输出 | 195 / 686 | 36 / 92 |
| 预测变化样本 | 1225 | 184 |
| 类别翻转 | 344 | 56 |
| 投票未变但聚合预测变化 | 63 | 6 |
| LF 冲突 | 571 → 1227 | 82 → 164 |
| 概率变化样本 | 8848 | 1292 |
| 最大概率差的均值 | 0.044644 | 0.049231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.42% | 79.34% |
| 全量 Macro-F1 | 74.24% | 78.44% |

验证集：修复 55 · 退化 93 · 新增误标 37


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 1324 | 191 |
| lf_neg_negated_positive | 1139 | 173 |
| lf_neg_room_condition2 | 937 | 134 |
| lf_neg_value_money | 327 | 39 |
| lf_neg_lexicon_tail | 353 | 54 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cf0d2145f14aefc26d5f318e8332a064f7ae01b2b48f4bda7064d2125ff87afb | 953ad213bee3e274e5b0270f310ccdf74dfffe9330a6af65044db96cd0313f7d |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b6aff0fd07d846614f2b12d443db7bdff87b6f9b896094ca215ddb24e31b522f |
| Snorkel/weak_labels.csv | 0145e80a48aece836a3c725956beaf661830b5d3096c03e68c86da1381ef272c | 64bac70ef9ad71f13c4c4d44e4e3ef3d36b1748b4a89403340182a70ef81527b |

</details>
