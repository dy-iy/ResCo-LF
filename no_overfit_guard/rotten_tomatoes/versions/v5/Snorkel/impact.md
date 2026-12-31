# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 987 | 133 |
| LF 覆盖 | 3638 → 3926 | 458 → 504 |
| LF 新增 / 丢失覆盖 | 307 / 19 | 51 / 5 |
| 聚合输出 | 3638 → 3926 | 458 → 504 |
| 新增 / 丢失输出 | 307 / 19 | 51 / 5 |
| 预测变化样本 | 415 | 66 |
| 类别翻转 | 89 | 10 |
| 投票未变但聚合预测变化 | 12 | 2 |
| LF 冲突 | 184 → 246 | 22 → 30 |
| 概率变化样本 | 3331 | 448 |
| 最大概率差的均值 | 0.040070 | 0.045494 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.84% | 37.75% |
| 全量 Macro-F1 | 48.44% | 51.22% |

验证集：修复 41 · 退化 10 · 新增误标 20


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
| Snorkel/metrics.json | 17318914277a2d022291ab20cef1cd53dbdbeb638bee5d77fa905e273ded4d7c | dccd80a8b8c1b9f64b7a6deae916240be59785cdd39de554d8b58e81947b712b |
| results/lf_votes.csv | 62595066ce08c515f1b8578b1b2a7c30b2f720d7cefdd1e2bdf537b6507345aa | 093ab3b52e1aef1ecb11df623c0655924ef68b83bbe6212c84efca67253f84b5 |
| Snorkel/weak_labels.csv | 636a52b02746a5de7bb31f255e93019b83e00c6de854f082fb2257d91e1b8bd5 | c08dd0e0370e59e75ab6f5a612bd795d1c7946384f3a9116a86d24d0c042897e |

</details>
