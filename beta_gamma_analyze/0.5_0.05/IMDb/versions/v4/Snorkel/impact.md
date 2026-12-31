# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9867 | 1265 |
| LF 覆盖 | 12919 → 14553 | 1630 → 1835 |
| LF 新增 / 丢失覆盖 | 1719 / 85 | 221 / 16 |
| 聚合输出 | 12919 → 14553 | 1630 → 1835 |
| 新增 / 丢失输出 | 1719 / 85 | 221 / 16 |
| 预测变化样本 | 2563 | 323 |
| 类别翻转 | 759 | 86 |
| 投票未变但聚合预测变化 | 137 | 10 |
| LF 冲突 | 971 → 1338 | 117 → 160 |
| 概率变化样本 | 10875 | 1388 |
| 最大概率差的均值 | 0.091637 | 0.091465 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.68% | 64.00% |
| 全量 Macro-F1 | 68.49% | 73.82% |

验证集：修复 225 · 退化 42 · 新增误标 82


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 506 | 63 |
| lf_neg_disappoint_tail_balance | 4840 | 641 |
| lf_pos_craft_praise_balance | 3638 | 450 |
| lf_neg_frustration_pattern | 1350 | 176 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fd6be029d4c8a051d93052d727a5b7c27017c8d3afe8ed04d5baff3648463bf5 | 6e794a46e9eea645ef33c8571eec41ac0aa8298489da292f1c8829088aaed953 |
| results/lf_votes.csv | 4c9aca50be6e749c4e6e8d08f72debe71656c2920408ed1ef8e2c1916eb16b0e | c46be36a9d8b1c2514c3ac4a328f7bf435256de32dd13a3acbbbbfedaca3a3d5 |
| Snorkel/weak_labels.csv | a937ae9f3adbc44ca6153aa0e6bfa1039721576ad4a0b48ea5dca9e040752e15 | e4863aa593d2f1c1a0e778d250b11c2ec69560c2b682e5d5251c9126a33e7bfe |

</details>
