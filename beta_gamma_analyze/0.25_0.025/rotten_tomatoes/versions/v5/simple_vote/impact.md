# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1187 | 142 |
| LF 覆盖 | 3439 → 3727 | 424 → 460 |
| LF 新增 / 丢失覆盖 | 288 / 0 | 36 / 0 |
| 聚合输出 | 3377 → 3649 | 414 → 443 |
| 新增 / 丢失输出 | 302 / 30 | 37 / 8 |
| 预测变化样本 | 332 | 46 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 107 → 169 | 16 → 27 |
| 概率变化样本 | 386 | 51 |
| 最大概率差的均值 | 0.020125 | 0.021366 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.24% | 35.68% |
| 全量 Macro-F1 | 47.41% | 49.79% |

验证集：修复 33 · 退化 7 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexbalance_hedged | 669 | 85 |
| lf_neg_draggy_or_copout | 81 | 12 |
| lf_neg_ironic_dismissal | 123 | 16 |
| lf_pos_affirmative_praise | 106 | 15 |
| lf_neg_lexbalance_v2 | 272 | 30 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dc447ef702f8dc63c974c0be703c56093a55c6bca96c665955bdac7ec6f66c2e | 737c77a69262863d7dc89ecec20ec8c493bb0c91fc4007ac4490ef86dcd6e62b |
| results/lf_votes.csv | 9a50e09afbc596cf4acb8dd52eb34679d98518bf6b476658119da10fe086a263 | f79d2ffade9dce8dffb46af8d56e03da223f478bb6cf55b609f41f4ba982b3b1 |
| simple_vote/weak_labels.csv | 753bb0d571942ca9879beab768ca61e5f1da2ddabb64436add447eb16080694c | 59262cc0697cb409d1e3795b7777278d2cb36672289fa177aa9cf595cc65c9a8 |

</details>
