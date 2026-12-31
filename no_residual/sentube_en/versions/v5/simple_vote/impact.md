# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 905 | 222 |
| LF 覆盖 | 8317 → 8539 | 1249 → 1294 |
| LF 新增 / 丢失覆盖 | 222 / 0 | 45 / 0 |
| 聚合输出 | 8304 → 8525 | 1248 → 1294 |
| 新增 / 丢失输出 | 222 / 1 | 46 / 0 |
| 预测变化样本 | 223 | 46 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 50 → 51 | 3 → 3 |
| 概率变化样本 | 223 | 46 |
| 最大概率差的均值 | 0.009852 | 0.014149 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.90% | 80.77% |
| 全量 Macro-F1 | 89.51% | 90.42% |

验证集：修复 46 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_profanity_rant_nonpromo | 815 | 200 |
| lf_timestamp_video_reaction | 76 | 22 |
| lf_discourse_hedge_qualify | 23 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 49489c856a53a0a79dd686c929edd4c845bdc3cb2b1c24c8d6a65201da589079 | a39260e508c04503d096a2bc98b6f0c9c7a2253b5b74b1901b7f819286fc3d1a |
| results/lf_votes.csv | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 | 64cdb8a459bff4d171ae7192828af9d61e0f12d32d0fc96ced69c9e024e7eb3d |
| simple_vote/weak_labels.csv | 4e7370971593e598b6e3eec1c475c4ecebd00039591f2885e27d404ca7c327ef | 337678d281800463a4ea53718cd7e4562465b05058482c5973843a4dce8d8031 |

</details>
