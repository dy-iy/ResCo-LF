# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 81 | 15 |
| LF 覆盖 | 1271 → 1284 | 101 → 106 |
| LF 新增 / 丢失覆盖 | 13 / 0 | 5 / 0 |
| 聚合输出 | 1243 → 1261 | 98 → 104 |
| 新增 / 丢失输出 | 19 / 1 | 6 / 0 |
| 预测变化样本 | 20 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 32 → 36 | 3 → 3 |
| 概率变化样本 | 23 | 6 |
| 最大概率差的均值 | 0.005338 | 0.022222 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.83% | 85.00% |
| 全量 Macro-F1 | 88.92% | 91.00% |

验证集：修复 5 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nostalgia_time_reflection_ham | 42 | 5 |
| lf_long_commercial_pitch_lex | 39 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fa8fe1c9c466bba1414a2cdc57d3f93f96391057e93ec930df6aba0f2f70cade | 5d756cce7667a5bf2f1026ba8871a98cad4383178c34ac5ebdae234ea939b965 |
| results/lf_votes.csv | 3f352a61316c2762c60b2ba254c13c5cd96ce54ae4312ea7ef0be2c68383e489 | e81f558216c1d5e6db20037d92a2890cd4b86155ea88d7691a80092b3c5047b8 |
| simple_vote/weak_labels.csv | ab4002edc44b27aef09063b58984a6cdaae9778d9daeb25841c3df330aa54543 | 2465b61eef71abe400f6cb7478dc8fde9802ac09433eb495d76d7c51438d3473 |

</details>
