# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1062 | 146 |
| LF 覆盖 | 2539 → 3059 | 292 → 374 |
| LF 新增 / 丢失覆盖 | 520 / 0 | 82 / 0 |
| 聚合输出 | 2510 → 2992 | 288 → 364 |
| 新增 / 丢失输出 | 520 / 38 | 82 / 6 |
| 预测变化样本 | 562 | 89 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 91 | 5 → 16 |
| 概率变化样本 | 572 | 92 |
| 最大概率差的均值 | 0.033232 | 0.042567 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 28.26% |
| 全量 Macro-F1 | 32.96% | 41.24% |

验证集：修复 74 · 退化 4 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_praise | 500 | 70 |
| lf_neg_dismissive_phrase | 217 | 35 |
| lf_neg_craft_balance | 249 | 28 |
| lf_pos_works_delivers | 114 | 13 |
| lf_neg_concessive_but | 37 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | d535a54db191409b7f7e9d7d636af8d18b3d9356a8c8202a2daa46db24feafa0 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 9db6e17d0908e3fccca9d60bb3aa759c6b2441f57c46b16e31d26f66ad38c454 |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | 1f8735e96ed301a599fc65c530cdc890d8919ce24d4a85429c3764d8f99da4b1 |

</details>
