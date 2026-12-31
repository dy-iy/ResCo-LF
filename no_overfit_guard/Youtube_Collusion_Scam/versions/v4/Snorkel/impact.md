# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 494 | 135 |
| LF 覆盖 | 604 → 927 | 207 → 268 |
| LF 新增 / 丢失覆盖 | 325 / 2 | 62 / 1 |
| 聚合输出 | 604 → 927 | 207 → 268 |
| 新增 / 丢失输出 | 325 / 2 | 62 / 1 |
| 预测变化样本 | 345 | 67 |
| 类别翻转 | 18 | 4 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 6 → 19 | 3 → 4 |
| 概率变化样本 | 749 | 208 |
| 最大概率差的均值 | 0.154422 | 0.141519 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.58% | 84.74% |
| 全量 Macro-F1 | 78.84% | 90.46% |

验证集：修复 61 · 退化 2 · 新增误标 5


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
| Snorkel/metrics.json | f6216b1bcebee152a4b21a34950899101b92018bba2182837bc8127e908ad76a | d98684300a63597de92fd583ad56332c7f369cbb93f87846a2c8a024606b0a0c |
| results/lf_votes.csv | 13b2e56285c31ee78859fe3dd8ceb006f8ffd1b18a14b892a4d3225a069e05f9 | dd0036ad8958b33cc8c7825530956157536422172c420de7fb53b01a42461bb0 |
| Snorkel/weak_labels.csv | 57f27fbae24cb5fa461933686feb37260594d0ec266e15d3df663fbf6d73ac57 | 17d55ad23a481135fb81799ffe7661230d650fdc60928be1bd68167be110ae11 |

</details>
