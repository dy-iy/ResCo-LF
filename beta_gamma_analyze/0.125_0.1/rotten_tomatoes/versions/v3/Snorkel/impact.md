# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 904 | 129 |
| LF 覆盖 | 2539 → 2923 | 292 → 356 |
| LF 新增 / 丢失覆盖 | 384 / 0 | 64 / 0 |
| 聚合输出 | 2539 → 2923 | 292 → 356 |
| 新增 / 丢失输出 | 384 / 0 | 64 / 0 |
| 预测变化样本 | 434 | 67 |
| 类别翻转 | 50 | 3 |
| 投票未变但聚合预测变化 | 25 | 2 |
| LF 冲突 | 36 → 76 | 5 → 9 |
| 概率变化样本 | 2749 | 337 |
| 最大概率差的均值 | 0.048298 | 0.049749 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 27.14% |
| 全量 Macro-F1 | 33.15% | 40.08% |

验证集：修复 58 · 退化 2 · 新增误标 9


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
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | f3488b6ea8f4f6f81255514dcbec9d1f5b40833065566d77c6432daa20ef722e |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | b3f06f68d49d103386cdb790505728efd8ff6e1e9ba9be88606c04ab549f7b32 |

</details>
