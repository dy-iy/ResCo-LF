# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 353 | 133 |
| LF 覆盖 | 511 → 604 | 153 → 207 |
| LF 新增 / 丢失覆盖 | 93 / 0 | 54 / 0 |
| 聚合输出 | 511 → 604 | 153 → 207 |
| 新增 / 丢失输出 | 93 / 0 | 54 / 0 |
| 预测变化样本 | 96 | 55 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 6 | 0 → 3 |
| 概率变化样本 | 401 | 139 |
| 最大概率差的均值 | 0.034057 | 0.069756 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.03% | 65.58% |
| 全量 Macro-F1 | 64.91% | 78.84% |

验证集：修复 52 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_lexicon_balance | 72 | 51 |
| lf_solicit_dm_handshake | 96 | 38 |
| lf_value_macro_debate_balance | 33 | 15 |
| lf_multi_speaker_profit_amounts | 219 | 53 |
| lf_debate_objection_no_pitch | 19 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6c1f9463bd8d5af325706e46cdb45cc4114c1cf8502108faa50f80b3571ee83f | f6216b1bcebee152a4b21a34950899101b92018bba2182837bc8127e908ad76a |
| results/lf_votes.csv | 4723f3004d64bee8bc32acaa039b563b5d395e82c04c1f7bd659e27a91fd03b4 | 13b2e56285c31ee78859fe3dd8ceb006f8ffd1b18a14b892a4d3225a069e05f9 |
| Snorkel/weak_labels.csv | 24f882f5fba1fb7ff388a329d71b0e8f503d90308c60f4ae572ed79d4a9549b3 | 57f27fbae24cb5fa461933686feb37260594d0ec266e15d3df663fbf6d73ac57 |

</details>
