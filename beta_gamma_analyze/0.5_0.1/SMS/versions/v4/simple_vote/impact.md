# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1143 | 129 |
| LF 覆盖 | 2029 → 2603 | 242 → 298 |
| LF 新增 / 丢失覆盖 | 574 / 0 | 56 / 0 |
| 聚合输出 | 2023 → 2595 | 241 → 296 |
| 新增 / 丢失输出 | 573 / 1 | 56 / 1 |
| 预测变化样本 | 574 | 57 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 18 | 1 → 2 |
| 概率变化样本 | 574 | 57 |
| 最大概率差的均值 | 0.062714 | 0.057000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.00% | 58.60% |
| 全量 Macro-F1 | 75.62% | 80.74% |

验证集：修复 54 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_warm_social_ham | 755 | 71 |
| lf_textspeak_warm_ham | 412 | 50 |
| lf_informal_future_ham | 107 | 18 |
| lf_media_promo_spam | 67 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f725fe9e480a2e523d648b3b8cc3cfec6b380214c4e38de662eb146799f387f5 | 078773669b9d6fc8f0ca9e68a33af3f7455a49506287b1b8ce624deaf506d22c |
| results/lf_votes.csv | b7278ab9e71dcecc4e8fc1257aff35772f09b532c55c42a89ee77b2e3a29131e | 2c3a7d2f990da214ed6ad21fb968b1563ffa283d363bd45cdc8d169a5eea0ea3 |
| simple_vote/weak_labels.csv | b934f25703feb9e241935519a09e5419143bc9171fbd1405751114e6aa43ae34 | c7b000751a9ddfa2f8d8d6613c580d3704d231aeb5cb19db6ba94e3ee2b57e39 |

</details>
