# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3417 | 474 |
| LF 覆盖 | 11240 → 10901 | 1622 → 1584 |
| LF 新增 / 丢失覆盖 | 298 / 637 | 48 / 86 |
| 聚合输出 | 10874 → 10179 | 1570 → 1495 |
| 新增 / 丢失输出 | 539 / 1234 | 87 / 162 |
| 预测变化样本 | 2105 | 295 |
| 类别翻转 | 332 | 46 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 1324 | 82 → 175 |
| 概率变化样本 | 2424 | 346 |
| 最大概率差的均值 | 0.094525 | 0.093875 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 76.12% |
| 全量 Macro-F1 | 75.82% | 79.26% |

验证集：修复 76 · 退化 158 · 新增误标 57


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
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 1b9d6163bf95ee8bf833ce4f56dfa570afe9d9c8cc2e1472170a4b5dc146a847 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b4ea33aedefa700fbdd97aa813ab5be348586a376480a748ac6b97279f4c4dce |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 9bac71d67f61f5cf254d4c648ebe95beeda60397cd9f8b603e1aaa663c954440 |

</details>
