# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 353 | 133 |
| LF 覆盖 | 511 → 604 | 153 → 207 |
| LF 新增 / 丢失覆盖 | 93 / 0 | 54 / 0 |
| 聚合输出 | 510 → 600 | 153 → 205 |
| 新增 / 丢失输出 | 91 / 1 | 52 / 0 |
| 预测变化样本 | 92 | 52 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 6 | 0 → 3 |
| 概率变化样本 | 94 | 53 |
| 最大概率差的均值 | 0.037049 | 0.084957 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.03% | 65.58% |
| 全量 Macro-F1 | 64.91% | 79.23% |

验证集：修复 51 · 退化 0 · 新增误标 1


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
| simple_vote/metrics.json | 40d2955edb96e3662941500f871f5471c9915d24d08d4368c181460cd65f83b7 | 9e96d63cd4cfa97779b3346827a2fc479987c74650cef7d620f6fe701de1677f |
| results/lf_votes.csv | 4723f3004d64bee8bc32acaa039b563b5d395e82c04c1f7bd659e27a91fd03b4 | 13b2e56285c31ee78859fe3dd8ceb006f8ffd1b18a14b892a4d3225a069e05f9 |
| simple_vote/weak_labels.csv | 4a53503bb80c4afda78d094c66465934ab3edce79e0aa28dffae8df5193867b9 | bc97baeb3d6ff94b3c38f7a1d7be3698dbbd8cc3ab3b47a708195ac7ab1973d3 |

</details>
