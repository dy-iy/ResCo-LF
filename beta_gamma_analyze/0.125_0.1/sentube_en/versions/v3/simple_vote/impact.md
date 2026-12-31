# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3086 | 442 |
| LF 覆盖 | 2589 → 5158 | 423 → 785 |
| LF 新增 / 丢失覆盖 | 2569 / 0 | 362 / 0 |
| 聚合输出 | 2583 → 5150 | 421 → 784 |
| 新增 / 丢失输出 | 2570 / 3 | 363 / 0 |
| 预测变化样本 | 2573 | 363 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 44 | 3 → 3 |
| 概率变化样本 | 2598 | 364 |
| 最大概率差的均值 | 0.113829 | 0.113140 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.22% | 48.88% |
| 全量 Macro-F1 | 58.04% | 77.50% |

验证集：修复 363 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_conversational_nonquestion | 1567 | 229 |
| lf_obfuscated_domain_claim | 18 | 5 |
| lf_search_hype_funnel | 85 | 6 |
| lf_lol_reaction_casual | 1157 | 182 |
| lf_personal_opinion_lexicon | 548 | 60 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2d15ba12fff25f87a20f790112ac6d0a5f401bed0429f87f37ec945565085bc7 | 64791c05665d76212d56b1b8a291f032ad5c6a8365fc6cf9e7ce1d0f19fe8609 |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | cee09a3557a5107d1982a5c9c8af6fd6ca7a9cff5dcf6ed41b21b6a03dbf0461 |
| simple_vote/weak_labels.csv | dab3b0ec602334adbad70f8025914964db2e1967689dda2a339cce1ffec269e8 | 3ded73ca23a1a4ca6b928f655272314c2ffb87765170e5ce7e9b5412404d9b95 |

</details>
