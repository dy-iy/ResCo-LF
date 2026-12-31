# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 904 | 129 |
| LF 覆盖 | 2539 → 2923 | 292 → 356 |
| LF 新增 / 丢失覆盖 | 384 / 0 | 64 / 0 |
| 聚合输出 | 2510 → 2863 | 288 → 350 |
| 新增 / 丢失输出 | 389 / 36 | 65 / 3 |
| 预测变化样本 | 425 | 68 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 76 | 5 → 9 |
| 概率变化样本 | 430 | 70 |
| 最大概率差的均值 | 0.024826 | 0.032003 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.04% |
| 全量 Macro-F1 | 32.96% | 40.09% |

验证集：修复 58 · 退化 1 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_discourse_net | 509 | 63 |
| lf_neg_hedged_dismissal | 136 | 25 |
| lf_pos_craft_grace | 205 | 32 |
| lf_pos_worth_look | 48 | 7 |
| lf_neg_recommendation_avoid | 21 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | a5ad724a001e9a16b241b28e3c5f6aa807dfe2d6bce15ee9a148afb7073307df |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | 7ff67854b7ef2c2689fcaac5c210f4008028365f811a2aa464d976ddb7d12f45 |

</details>
