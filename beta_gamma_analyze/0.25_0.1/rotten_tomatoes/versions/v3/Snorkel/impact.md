# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 757 | 106 |
| LF 覆盖 | 2539 → 2794 | 292 → 338 |
| LF 新增 / 丢失覆盖 | 255 / 0 | 46 / 0 |
| 聚合输出 | 2539 → 2794 | 292 → 338 |
| 新增 / 丢失输出 | 255 / 0 | 46 / 0 |
| 预测变化样本 | 332 | 49 |
| 类别翻转 | 77 | 3 |
| 投票未变但聚合预测变化 | 13 | 1 |
| LF 冲突 | 36 → 99 | 5 → 12 |
| 概率变化样本 | 2620 | 319 |
| 最大概率差的均值 | 0.052075 | 0.051204 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 25.82% |
| 全量 Macro-F1 | 33.15% | 38.61% |

验证集：修复 43 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_dismissal_phrase | 140 | 23 |
| lf_neg_lexicon_balance_v2 | 433 | 53 |
| lf_pos_craft_praise | 64 | 11 |
| lf_neg_not_quite | 157 | 18 |
| lf_pos_modest_watchable | 36 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | f9ec6be78d66eb70820401971a85bcba8043c0a05c2522781e29cd5642b31830 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | c94a41255cc4c99295c3473a9574586b42b8f6b08b77abceae04ece65fd96857 |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | aaca48712e2076ed16cc568e9f1a1492d845a2422f7e0347f3c113b7bb0cf280 |

</details>
