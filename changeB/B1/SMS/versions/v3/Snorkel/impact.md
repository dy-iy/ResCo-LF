# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 312 | 36 |
| LF 覆盖 | 571 → 875 | 63 → 98 |
| LF 新增 / 丢失覆盖 | 304 / 0 | 35 / 0 |
| 聚合输出 | 571 → 875 | 63 → 98 |
| 新增 / 丢失输出 | 304 / 0 | 35 / 0 |
| 预测变化样本 | 305 | 35 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 0 |
| 概率变化样本 | 873 | 98 |
| 最大概率差的均值 | 0.010803 | 0.011116 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 12.80% |
| 全量 Macro-F1 | 23.98% | 30.62% |

验证集：修复 35 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_request_coordination | 312 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 432099c4177031254c1c2cafe3b254ccdb0bb6823ee3ae9082c8a3e587eeae63 | 8e7c534ac0a9bcd488b4a3b679c3aaf713e6ba16f0eab140c0747bf75fa6c15b |
| results/lf_votes.csv | 56485e7d34e22a8563f4f41ad3ae0764db907ccc1b8dd0fd9952bf48d63dc65e | b4ffb925115b21c65f7ef90d3b52b62e9d49fca359ebd2ea5a508954dfd81b2f |
| Snorkel/weak_labels.csv | c0dc30cdde138ec43c571988abfe5120332b849309bd44eedbf62b5483f1cf4b | d5140e4ccfdd364e76fd2d00bb5bbc188fe9d2fbbc8b76c5c009f3ba2a20f20f |

</details>
