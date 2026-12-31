# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 889 | 106 |
| LF 覆盖 | 2603 → 2813 | 298 → 327 |
| LF 新增 / 丢失覆盖 | 215 / 5 | 31 / 2 |
| 聚合输出 | 2595 → 2801 | 296 → 327 |
| 新增 / 丢失输出 | 219 / 13 | 33 / 2 |
| 预测变化样本 | 232 | 35 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 21 | 2 → 1 |
| 概率变化样本 | 235 | 35 |
| 最大概率差的均值 | 0.025049 | 0.034500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.60% | 65.20% |
| 全量 Macro-F1 | 80.74% | 86.22% |

验证集：修复 33 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_media_promo_spam | 20 | 7 |
| lf_spam_premium_call_pattern | 298 | 32 |
| lf_casual_reaction_ham | 336 | 43 |
| lf_spam_adult_invite_combo | 46 | 4 |
| lf_personal_query_ham | 240 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 078773669b9d6fc8f0ca9e68a33af3f7455a49506287b1b8ce624deaf506d22c | b84884c19f0f83ef38d050b1ed6d0eec9bbeaf0ff1ee688df3d2e06bf2c91a3d |
| results/lf_votes.csv | 2c3a7d2f990da214ed6ad21fb968b1563ffa283d363bd45cdc8d169a5eea0ea3 | 9eb534d16ec252447e42005c8edba8a4d1a15bef8e8f04d58818bdfd4338ebfc |
| simple_vote/weak_labels.csv | c7b000751a9ddfa2f8d8d6613c580d3704d231aeb5cb19db6ba94e3ee2b57e39 | 8d7afcea2b09d3ef0427acd4563990afa707fd8a6245388a4544628b0fa0b94e |

</details>
