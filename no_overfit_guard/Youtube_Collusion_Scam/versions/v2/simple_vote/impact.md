# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 394 | 126 |
| LF 覆盖 | 309 → 511 | 96 → 153 |
| LF 新增 / 丢失覆盖 | 202 / 0 | 57 / 0 |
| 聚合输出 | 309 → 510 | 96 → 153 |
| 新增 / 丢失输出 | 202 / 1 | 57 / 0 |
| 预测变化样本 | 203 | 57 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 0 |
| 概率变化样本 | 203 | 57 |
| 最大概率差的均值 | 0.080812 | 0.092532 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 49.03% |
| 全量 Macro-F1 | 45.17% | 64.91% |

验证集：修复 57 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_expert_praise_profit_echo | 230 | 72 |
| lf_anti_scam_warning_thread | 85 | 24 |
| lf_lifechange_story_help_seeker | 102 | 37 |
| lf_market_regulation_debate_balance | 20 | 10 |
| lf_creator_critique_no_solicitation | 12 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 40d2955edb96e3662941500f871f5471c9915d24d08d4368c181460cd65f83b7 |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 4723f3004d64bee8bc32acaa039b563b5d395e82c04c1f7bd659e27a91fd03b4 |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 4a53503bb80c4afda78d094c66465934ab3edce79e0aa28dffae8df5193867b9 |

</details>
