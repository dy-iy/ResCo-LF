# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 428 | 143 |
| LF 覆盖 | 927 → 942 | 268 → 276 |
| LF 新增 / 丢失覆盖 | 33 / 18 | 10 / 2 |
| 聚合输出 | 917 → 937 | 266 → 275 |
| 新增 / 丢失输出 | 39 / 19 | 11 / 2 |
| 预测变化样本 | 58 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 20 | 4 → 4 |
| 概率变化样本 | 62 | 15 |
| 最大概率差的均值 | 0.022538 | 0.020242 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.74% | 87.99% |
| 全量 Macro-F1 | 90.73% | 93.10% |

验证集：修复 11 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_banter_no_solicit_balance | 133 | 50 |
| lf_testimonial_solicit_balance | 265 | 85 |
| lf_multispeaker_pitch_balance | 129 | 48 |
| lf_telegram_handle_testimonial | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cc604d43fe416b350478777d9db8e42825e3703acab5c35994fcd34dca993bb6 | cbc82b86d166b03de758aae72422e0090e1a09392dd54d923734b3ddc738a947 |
| results/lf_votes.csv | dd0036ad8958b33cc8c7825530956157536422172c420de7fb53b01a42461bb0 | 1a12b8a547a51e46888301dc04e36041b1a64ed71e23ef57a4633f0b84babed3 |
| simple_vote/weak_labels.csv | fc1238a01cab62f60472b840149a4536683abb5316cbdf9e0265521d5178ee42 | 7196b2d6d1a977fb676fc6fa17060bc856d7723e0190d9f619fd8791b0ad3746 |

</details>
