# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 394 | 126 |
| LF 覆盖 | 309 → 511 | 96 → 153 |
| LF 新增 / 丢失覆盖 | 202 / 0 | 57 / 0 |
| 聚合输出 | 309 → 511 | 96 → 153 |
| 新增 / 丢失输出 | 202 / 0 | 57 / 0 |
| 预测变化样本 | 203 | 57 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 0 |
| 概率变化样本 | 388 | 109 |
| 最大概率差的均值 | 0.073277 | 0.080314 |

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
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 6c1f9463bd8d5af325706e46cdb45cc4114c1cf8502108faa50f80b3571ee83f |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 4723f3004d64bee8bc32acaa039b563b5d395e82c04c1f7bd659e27a91fd03b4 |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 24f882f5fba1fb7ff388a329d71b0e8f503d90308c60f4ae572ed79d4a9549b3 |

</details>
