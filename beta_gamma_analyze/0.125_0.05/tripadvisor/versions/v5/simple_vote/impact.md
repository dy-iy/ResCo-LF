# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1190 | 173 |
| LF 覆盖 | 11038 → 11089 | 1607 → 1607 |
| LF 新增 / 丢失覆盖 | 174 / 123 | 25 / 25 |
| 聚合输出 | 10514 → 10559 | 1524 → 1525 |
| 新增 / 丢失输出 | 250 / 205 | 37 / 36 |
| 预测变化样本 | 458 | 74 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 889 → 949 | 134 → 138 |
| 概率变化样本 | 534 | 88 |
| 最大概率差的均值 | 0.017366 | 0.020327 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.69% | 78.85% |
| 全量 Macro-F1 | 81.14% | 82.29% |

验证集：修复 26 · 退化 23 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 429 | 66 |
| lf_lb_neg_disappointment_tail | 448 | 72 |
| lf_structural_negative_warning | 229 | 34 |
| lf_lb_neg_booking_value_tail | 72 | 10 |
| lf_neg_pattern_expectation_mismatch | 166 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee90ffeba4c7e2e26ef624fa3aa341e1ced7191e714614a4cb76b43f681d19f6 | df3d18d60a6862b06322a0a638af2e7ed541d0c2d68980bc683cbb74db642e35 |
| results/lf_votes.csv | 2d0a96e8a3177b935d07bf21f980fa3922e898b6f90d9b9c25118396f16775a5 | 2da120d1dc9b5ea573f35dbc2085e2cc1a19a9a543d7a3797c553804fb54c002 |
| simple_vote/weak_labels.csv | 0ee8c408e4496613c55d62097f8f5673a520d4b4deec1a72fb49d13d553e4ea6 | 6b98eaf4b184cfe3fcb3272de5f6b796a28f2009539846b1492e34cbf4777639 |

</details>
