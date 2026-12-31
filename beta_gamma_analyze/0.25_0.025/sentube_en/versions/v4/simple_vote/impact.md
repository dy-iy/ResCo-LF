# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3516 | 498 |
| LF 覆盖 | 4759 → 6357 | 675 → 912 |
| LF 新增 / 丢失覆盖 | 1598 / 0 | 237 / 0 |
| 聚合输出 | 4752 → 6348 | 674 → 911 |
| 新增 / 丢失输出 | 1602 / 6 | 237 / 0 |
| 预测变化样本 | 1609 | 237 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 42 → 58 | 3 → 3 |
| 概率变化样本 | 1625 | 237 |
| 最大概率差的均值 | 0.071338 | 0.073970 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.95% | 56.74% |
| 全量 Macro-F1 | 72.27% | 79.11% |

验证集：修复 237 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_short_reaction | 1807 | 271 |
| lf_contrastive_opinion_non_spam | 1103 | 143 |
| lf_conversational_hedge_stance | 628 | 80 |
| lf_ownership_experience_non_spam | 437 | 49 |
| lf_open_discussion_question | 128 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2924dc0b80d636c0e353eed693acd7e44d028c8f2528c6e7101d2f9bc81dbd7a | 9de2b708626205edfa4a1259f447a3a59c1aa5c3d285e1e7749384babf1862e4 |
| results/lf_votes.csv | 43e6c33f14fdee1fa1c5d38d759bd4ad47b00252498c2eabaf564479e6d314f5 | 934c76851ffaf6b344949507243ab2b7bb18cb59cf8460bfa4ee0ae4e984623c |
| simple_vote/weak_labels.csv | 9a8ac4122f79a6a04eaeb0f952018280536b8197e0c112faacfa5effe519e726 | ba8c04f4ba773a2d3dc8d436af0d43c206b01c84615821f7209d148d931a8c47 |

</details>
