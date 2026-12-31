# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 494 | 135 |
| LF 覆盖 | 604 → 927 | 207 → 268 |
| LF 新增 / 丢失覆盖 | 325 / 2 | 62 / 1 |
| 聚合输出 | 600 → 917 | 205 → 266 |
| 新增 / 丢失输出 | 327 / 10 | 64 / 3 |
| 预测变化样本 | 342 | 67 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 19 | 3 → 4 |
| 概率变化样本 | 345 | 68 |
| 最大概率差的均值 | 0.137055 | 0.108252 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.58% | 84.74% |
| 全量 Macro-F1 | 79.23% | 90.73% |

验证集：修复 61 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_independent_risk_discussion | 10 | 2 |
| lf_value_macro_debate_balance | 11 | 6 |
| lf_crypto_banter_no_solicit_balance | 386 | 115 |
| lf_ticker_question_banter_zero | 387 | 114 |
| lf_ada_cycle_community_lexicon | 310 | 101 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9e96d63cd4cfa97779b3346827a2fc479987c74650cef7d620f6fe701de1677f | cc604d43fe416b350478777d9db8e42825e3703acab5c35994fcd34dca993bb6 |
| results/lf_votes.csv | 13b2e56285c31ee78859fe3dd8ceb006f8ffd1b18a14b892a4d3225a069e05f9 | dd0036ad8958b33cc8c7825530956157536422172c420de7fb53b01a42461bb0 |
| simple_vote/weak_labels.csv | bc97baeb3d6ff94b3c38f7a1d7be3698dbbd8cc3ab3b47a708195ac7ab1973d3 | fc1238a01cab62f60472b840149a4536683abb5316cbdf9e0265521d5178ee42 |

</details>
