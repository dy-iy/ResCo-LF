# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14599 | 1884 |
| LF 覆盖 | 22124 → 24012 | 2845 → 3084 |
| LF 新增 / 丢失覆盖 | 1888 / 0 | 239 / 0 |
| 聚合输出 | 21372 → 23135 | 2742 → 2983 |
| 新增 / 丢失输出 | 2203 / 440 | 288 / 47 |
| 预测变化样本 | 2681 | 341 |
| 类别翻转 | 38 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2081 → 3068 | 267 → 378 |
| 概率变化样本 | 4058 | 507 |
| 最大概率差的均值 | 0.046045 | 0.045286 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.61% | 70.50% |
| 全量 Macro-F1 | 75.70% | 78.75% |

验证集：修复 217 · 退化 31 · 新增误标 77


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_neg_transaction | 5625 | 700 |
| lf_lex_pos_return_intent | 6715 | 906 |
| lf_lex_neg_faint_mixed | 4192 | 520 |
| lf_struct_neg_service_dialogue | 1421 | 189 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6697f37e79d4813a3406f1c73c2ac779e07ec24126a059166a32b323b6db57ba | 16e854d1ab0aa0c6e0d150d882e4ca879ed47c6fe39d57a0c60550b1ca8576c9 |
| results/lf_votes.csv | bbb8c4b888ea47bdbbcaee5680be8befa3f0ec142d7e8a4f114f088d365bd0b2 | b019ebb791f5e15f9e3563883a245edb8d679bdb3cdb3200f36ee08cf2779ff2 |
| simple_vote/weak_labels.csv | 2f89e7f287411e35dd54f2a29c6f4183847684bf5efd0301867639a4d7bde0cb | 6d1bb630bb00e48ee23e6c8a8cc93c994b6722aac143de1036fdae9af032c047 |

</details>
