# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3091 | 459 |
| LF 覆盖 | 11240 → 10749 | 1622 → 1566 |
| LF 新增 / 丢失覆盖 | 195 / 686 | 36 / 92 |
| 聚合输出 | 10874 → 10118 | 1570 → 1476 |
| 新增 / 丢失输出 | 438 / 1194 | 70 / 164 |
| 预测变化样本 | 1860 | 267 |
| 类别翻转 | 228 | 33 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 1227 | 82 → 164 |
| 概率变化样本 | 2197 | 312 |
| 最大概率差的均值 | 0.082134 | 0.081966 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 75.63% |
| 全量 Macro-F1 | 75.82% | 78.46% |

验证集：修复 60 · 退化 151 · 新增误标 43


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
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | cf47ba0bbfe0c6b25265a20c164fc6d3a1c00d758880799a614c2d8e5c4898df |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b6aff0fd07d846614f2b12d443db7bdff87b6f9b896094ca215ddb24e31b522f |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 15a85e5bfcfb9a38ee545e23407e352195af0667a940da63190f74ce30b42793 |

</details>
