# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2441 | 368 |
| LF 覆盖 | 6036 → 6757 | 869 → 981 |
| LF 新增 / 丢失覆盖 | 721 / 0 | 112 / 0 |
| 聚合输出 | 5795 → 6513 | 833 → 939 |
| 新增 / 丢失输出 | 805 / 87 | 122 / 16 |
| 预测变化样本 | 893 | 138 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 330 → 437 | 55 → 70 |
| 概率变化样本 | 952 | 153 |
| 最大概率差的均值 | 0.046224 | 0.050555 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.53% | 45.89% |
| 全量 Macro-F1 | 55.13% | 60.53% |

验证集：修复 112 · 退化 12 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_discovery_platform_lex | 902 | 121 |
| lf_sports_highlight_lex | 326 | 52 |
| lf_workers_retail_lex | 660 | 112 |
| lf_world_politics_election_lex | 393 | 56 |
| lf_world_foreign_affairs_lex | 318 | 43 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dfd28ba4ad389f4d79bf3bfd4c9d5d244fa3bfe384086cfdcf0f295884f14b7c | a042054df46cc243c5e4a0ce1e5669ddcf6b471e22ec108852f5367bbccf2b0a |
| results/lf_votes.csv | eaef8db0c0c00ac845f6cf905bd7d51c5097532ef78983e1f42fbfa40e91acab | 76adaa02613c4729269d2e9a4f8e4430bb926dc7f33a2b0efd5fd01242359afd |
| simple_vote/weak_labels.csv | 26b9194093b1419480b37e26fc3cbd41ee58087c3796f1b36fc22020603a1c52 | d32f098533c3c3a8528b82148b2663bc989525b453bbd01d9973d5a2d1208a61 |

</details>
