# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 244 | 30 |
| LF 覆盖 | 2356 → 2524 | 340 → 356 |
| LF 新增 / 丢失覆盖 | 169 / 1 | 20 / 4 |
| 聚合输出 | 2332 → 2494 | 337 → 353 |
| 新增 / 丢失输出 | 171 / 9 | 20 / 4 |
| 预测变化样本 | 180 | 24 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 34 | 3 → 3 |
| 概率变化样本 | 180 | 24 |
| 最大概率差的均值 | 0.006405 | 0.006000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.30% | 16.10% |
| 全量 Macro-F1 | 22.57% | 24.25% |

验证集：修复 16 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 2 | 4 |
| lf_add_sexual_objectification_1 | 60 | 5 |
| lf_add_gender_hostility_stereotype_1 | 81 | 8 |
| lf_add_positive_female_mention_0 | 75 | 11 |
| lf_add_group_neg_stereotype_1 | 27 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ba7c2451510186da377dcd799f95d7d423e51d5d245fee2b3470d3fffcd0447f | 5384f8e8f33700e374bd73d13cf9f828ca83c2292a9e8a8a306b836254420927 |
| results/lf_votes.csv | c60afa1c3eb653828a4f07db6263b23d58f4388b2b375a782683c95aa5da5646 | 7e194d652d8d6d05146608f05f44ccef972c0621d13a3efccabb4a2ea7181e43 |
| simple_vote/weak_labels.csv | e5f894b589ff2198abaf88dacc894e4164d7ccde6a121da46b408f0f57e0f6dd | 1316d5effa3e62e34c473cade70583cc0f69a0edcc536d709822cb118d5ca4b1 |

</details>
