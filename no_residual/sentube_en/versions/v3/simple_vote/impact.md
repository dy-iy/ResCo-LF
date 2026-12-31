# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2179 | 339 |
| LF 覆盖 | 7390 → 8317 | 1109 → 1249 |
| LF 新增 / 丢失覆盖 | 930 / 3 | 142 / 2 |
| 聚合输出 | 7378 → 8304 | 1108 → 1248 |
| 新增 / 丢失输出 | 932 / 6 | 142 / 2 |
| 预测变化样本 | 939 | 144 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 47 → 50 | 3 → 3 |
| 概率变化样本 | 939 | 144 |
| 最大概率差的均值 | 0.041479 | 0.044944 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.04% | 77.90% |
| 全量 Macro-F1 | 84.99% | 89.51% |

验证集：修复 142 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_tech_spec_discussion | 1469 | 274 |
| lf_personal_ownership_experience | 706 | 74 |
| lf_comparative_eval_nonpromo | 343 | 40 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 652d32f233b4cb662322a2426dda890a5044e489026ef8ca00f5541d7423e957 | 49489c856a53a0a79dd686c929edd4c845bdc3cb2b1c24c8d6a65201da589079 |
| results/lf_votes.csv | 6e77f42273d0fbb1aada99993aaa9168be48b5f3b14196edeaa0a54425a9c119 | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 |
| simple_vote/weak_labels.csv | 002ee44a487b03a431e1c10b3d4521c5a8d2418365e06fd44e15bdf671eb7c6c | 4e7370971593e598b6e3eec1c475c4ecebd00039591f2885e27d404ca7c327ef |

</details>
