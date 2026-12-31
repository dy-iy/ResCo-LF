# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 987 | 133 |
| LF 覆盖 | 3638 → 3926 | 458 → 504 |
| LF 新增 / 丢失覆盖 | 307 / 19 | 51 / 5 |
| 聚合输出 | 3549 → 3814 | 446 → 491 |
| 新增 / 丢失输出 | 334 / 69 | 58 / 13 |
| 预测变化样本 | 412 | 72 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 184 → 246 | 22 → 30 |
| 概率变化样本 | 492 | 79 |
| 最大概率差的均值 | 0.025240 | 0.033505 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.37% | 37.65% |
| 全量 Macro-F1 | 48.07% | 51.47% |

验证集：修复 44 · 退化 9 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lb_pos_agreeable_net | 117 | 20 |
| lf_lb_negative_faint_praise | 681 | 77 |
| lf_lb_negative_unpleasant_vapid | 167 | 22 |
| lf_pat_pos_impact_craft_endorsement | 63 | 19 |
| lf_struct_neg_damning_faint_negation | 65 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 04a83e359aa237b47a78a453c1d0cf0cee79c13cd8ad73a24a7f4bffb21943e0 | 08d81d03e0ef7498b18014576af420b062bc646bbb7e419d6569f121c3ff3285 |
| results/lf_votes.csv | 62595066ce08c515f1b8578b1b2a7c30b2f720d7cefdd1e2bdf537b6507345aa | 093ab3b52e1aef1ecb11df623c0655924ef68b83bbe6212c84efca67253f84b5 |
| simple_vote/weak_labels.csv | 2bae7ca2a956131b64055f4c5fec16c95b174a26616c33bad65fa55db2bed9fc | bc15f7e224a2a60343c7f8ad0696d0a5099943874c5ae1f7360adfb76a13f499 |

</details>
