# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1148 | 149 |
| LF 覆盖 | 2539 → 3153 | 292 → 381 |
| LF 新增 / 丢失覆盖 | 614 / 0 | 89 / 0 |
| 聚合输出 | 2539 → 3153 | 292 → 381 |
| 新增 / 丢失输出 | 614 / 0 | 89 / 0 |
| 预测变化样本 | 691 | 97 |
| 类别翻转 | 77 | 8 |
| 投票未变但聚合预测变化 | 20 | 1 |
| LF 冲突 | 36 → 119 | 5 → 16 |
| 概率变化样本 | 2972 | 361 |
| 最大概率差的均值 | 0.046132 | 0.050674 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 29.01% |
| 全量 Macro-F1 | 33.15% | 42.40% |

验证集：修复 79 · 退化 3 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_dismiss_sentiment | 510 | 67 |
| lf_pos_craft_lexicon | 361 | 42 |
| lf_neg_dismissal_pattern | 165 | 29 |
| lf_neg_craft_critique | 102 | 18 |
| lf_pos_recommend_pattern | 92 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e0cd02edf9f88caeb9b176d4558a182b5b3885c9e255391dfafd7114f3590ea | 92045d871bd177bf1b67e2b424ea3eaba217cbd292445074eea4979c54f67dc4 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 9d50341b34e7b9ab64556bb985ec7d37c4a30efd91a214cfa4fdcfb148016f8c |
| Snorkel/weak_labels.csv | 048fd4826bc402b97a95ebbf4d6a9bd58ce4ed1096566485c7a14f3068db0e43 | 03cd5aea1dde12360e85f206996bbd0d20a22881db585631da42e9743c7a1266 |

</details>
