# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1148 | 149 |
| LF 覆盖 | 2539 → 3153 | 292 → 381 |
| LF 新增 / 丢失覆盖 | 614 / 0 | 89 / 0 |
| 聚合输出 | 2510 → 3067 | 288 → 371 |
| 新增 / 丢失输出 | 615 / 58 | 87 / 4 |
| 预测变化样本 | 679 | 93 |
| 类别翻转 | 6 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 119 | 5 → 16 |
| 概率变化样本 | 694 | 97 |
| 最大概率差的均值 | 0.040093 | 0.044992 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 28.45% |
| 全量 Macro-F1 | 32.96% | 41.81% |

验证集：修复 74 · 退化 2 · 新增误标 15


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
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | a3b4850d433ba9e9b6c26ff90c436a7eb866e25f1b6c0bf72eb8acfc44b15360 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 9d50341b34e7b9ab64556bb985ec7d37c4a30efd91a214cfa4fdcfb148016f8c |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | fd33532a24391979880c6dca1cda2aee8e099c8a8bfdcb8fea3a91ecf6c85c7e |

</details>
