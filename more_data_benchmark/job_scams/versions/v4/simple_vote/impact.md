# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 9035 | 1139 |
| LF 覆盖 | 7238 → 9635 | 917 → 1217 |
| LF 新增 / 丢失覆盖 | 2398 / 1 | 302 / 2 |
| 聚合输出 | 7139 → 9469 | 904 → 1180 |
| 新增 / 丢失输出 | 2491 / 161 | 314 / 38 |
| 预测变化样本 | 2653 | 352 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 129 → 293 | 16 → 52 |
| 概率变化样本 | 2684 | 355 |
| 最大概率差的均值 | 0.114667 | 0.120962 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.71% | 79.71% |
| 全量 Macro-F1 | 50.24% | 60.70% |

验证集：修复 303 · 退化 4 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_pitch_balance | 8 | 4 |
| lf_non_scam_prof_pipeline_balance | 9018 | 1131 |
| lf_scam_home_income_balance | 20 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4fbdfd921ece41935fb849ed8aa14da5fefd019262c21fc15f5f8fbab0fe45c9 | 04cda672cdaa2518a9f635f03a2b6c0343c7f8c938ac526c056df28ac2db6e6c |
| results/lf_votes.csv | f74e95ab958b44f291ef526519c7a68a5fca146b6c6e0755d4dbde772ba215f3 | f4c2f7c5d8346d85a42b95ccbcf96fc88bf900ab8021252a6ea3633eb11dc82c |
| simple_vote/weak_labels.csv | 2846abf82066101ed0e82c6aad53e858a182a4c327c6a0a16f5c45fcb7ff1881 | ead176935eda050c437067eec734efe53bbaed139b700c05a608dd831e638f41 |

</details>
