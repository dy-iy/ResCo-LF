# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 757 | 106 |
| LF 覆盖 | 2539 → 2794 | 292 → 338 |
| LF 新增 / 丢失覆盖 | 255 / 0 | 46 / 0 |
| 聚合输出 | 2510 → 2727 | 288 → 329 |
| 新增 / 丢失输出 | 268 / 51 | 47 / 6 |
| 预测变化样本 | 321 | 53 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 99 | 5 → 12 |
| 概率变化样本 | 333 | 54 |
| 最大概率差的均值 | 0.018741 | 0.024335 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 25.45% |
| 全量 Macro-F1 | 32.96% | 38.31% |

验证集：修复 43 · 退化 3 · 新增误标 4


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
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | c07bc58a22027bb283e466359a8655c7455063c639ff8ea96a32314f2cf8344d |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | c94a41255cc4c99295c3473a9574586b42b8f6b08b77abceae04ece65fd96857 |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | 51baa382bcd0a9680738de3e9b4b574155619fbfacca51498693689a081d193e |

</details>
