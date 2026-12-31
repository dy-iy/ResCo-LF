# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1120 | 152 |
| LF 覆盖 | 2539 → 2988 | 292 → 368 |
| LF 新增 / 丢失覆盖 | 449 / 0 | 76 / 0 |
| 聚合输出 | 2510 → 2919 | 288 → 360 |
| 新增 / 丢失输出 | 453 / 44 | 77 / 5 |
| 预测变化样本 | 499 | 82 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 102 | 5 → 10 |
| 概率变化样本 | 514 | 83 |
| 最大概率差的均值 | 0.029293 | 0.038263 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.32% |
| 全量 Macro-F1 | 32.96% | 39.31% |

验证集：修复 62 · 退化 2 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_balance | 660 | 87 |
| lf_neg_fail_constructions | 138 | 24 |
| lf_pos_qualified_works | 85 | 21 |
| lf_neg_lex_balance_tail | 225 | 21 |
| lf_neg_negation_quality | 55 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | ba99a9d8ac82234787cab9201ad11ed134e9acdd5eb221ed36ebf6dd2e59aeff |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 92041c37021b59c7ed4c18aea4a46a421f064e6134732d9e23b6ccdd0eb64b01 |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | cf2bf6de00d9dab2890aae9bdebd41a5a6acafccb5243efe19358aa38761d917 |

</details>
