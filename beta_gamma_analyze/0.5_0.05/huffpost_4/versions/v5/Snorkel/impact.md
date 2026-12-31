# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2441 | 368 |
| LF 覆盖 | 6036 → 6757 | 869 → 981 |
| LF 新增 / 丢失覆盖 | 721 / 0 | 112 / 0 |
| 聚合输出 | 6036 → 6757 | 869 → 981 |
| 新增 / 丢失输出 | 721 / 0 | 112 / 0 |
| 预测变化样本 | 835 | 128 |
| 类别翻转 | 114 | 16 |
| 投票未变但聚合预测变化 | 7 | 1 |
| LF 冲突 | 330 → 437 | 55 → 70 |
| 概率变化样本 | 6692 | 970 |
| 最大概率差的均值 | 0.086264 | 0.087737 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.38% | 46.91% |
| 全量 Macro-F1 | 55.53% | 60.84% |

验证集：修复 112 · 退化 9 · 新增误标 16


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
| Snorkel/metrics.json | 0f2cc0550a7beb3799b00d26d33a5e6e95426e5e5e38b3fc6cfd5fbd5c7d7359 | 6f20444a75e00d788b58493413d6ca2825322a889799a8eeec5be3e1c9bdb342 |
| results/lf_votes.csv | eaef8db0c0c00ac845f6cf905bd7d51c5097532ef78983e1f42fbfa40e91acab | 76adaa02613c4729269d2e9a4f8e4430bb926dc7f33a2b0efd5fd01242359afd |
| Snorkel/weak_labels.csv | fb1d2a9b56544f34d8189bd49ee7a7c7075759b0a3e70ad7bcff8a77cbe1aac5 | d44e93ec80d38f146a6817b627ad37bae83fc81e0a3a03a90cfffb5d349a1f45 |

</details>
