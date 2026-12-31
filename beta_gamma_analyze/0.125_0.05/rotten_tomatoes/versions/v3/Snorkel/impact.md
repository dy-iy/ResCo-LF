# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1026 | 135 |
| LF 覆盖 | 2539 → 3006 | 292 → 363 |
| LF 新增 / 丢失覆盖 | 467 / 0 | 71 / 0 |
| 聚合输出 | 2539 → 3006 | 292 → 363 |
| 新增 / 丢失输出 | 467 / 0 | 71 / 0 |
| 预测变化样本 | 526 | 79 |
| 类别翻转 | 59 | 8 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 36 → 91 | 5 → 14 |
| 概率变化样本 | 2526 | 308 |
| 最大概率差的均值 | 0.038648 | 0.045915 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 27.51% |
| 全量 Macro-F1 | 33.15% | 40.52% |

验证集：修复 64 · 退化 4 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_too_much_fail | 293 | 34 |
| lf_neg_post_contrast_lexicon | 233 | 26 |
| lf_pos_craft_style_lexicon | 337 | 46 |
| lf_neg_script_craft_critique | 155 | 17 |
| lf_pos_recommend_endorse | 161 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | 8bc4b9805a5bc72d707413629a36244142a725b2a09f61dd8036c90f8c9b54f8 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 537268da97529004a173f58d6abc02c57b582aace04161c5b84ba41aa16eeb61 |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | cd1c67cfcd67947223bae57675bd6b65cc21b9ec57e0f314def9cac78a774551 |

</details>
