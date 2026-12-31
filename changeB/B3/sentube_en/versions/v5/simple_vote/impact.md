# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1539 | 222 |
| LF 覆盖 | 3769 → 4831 | 565 → 717 |
| LF 新增 / 丢失覆盖 | 1062 / 0 | 152 / 0 |
| 聚合输出 | 3761 → 4818 | 563 → 716 |
| 新增 / 丢失输出 | 1063 / 6 | 153 / 0 |
| 预测变化样本 | 1069 | 153 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 19 | 3 → 3 |
| 概率变化样本 | 1070 | 153 |
| 最大概率差的均值 | 0.047222 | 0.047545 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.08% | 44.51% |
| 全量 Macro-F1 | 69.52% | 75.52% |

验证集：修复 151 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_third_party_recommendation_funnel | 11 | 4 |
| lf_short_casual_question | 1140 | 182 |
| lf_hedged_personal_opinion | 401 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8e4eb55c49c3ce3f1cc7dcbdaa3ec101367afc69e4d29b3aab5e8b22ce454c1e | 0aa19464abd123da6915f21b6271e2a17fdf6f4d1e978844ae7f3a31ccfe0887 |
| results/lf_votes.csv | c4f1ea06d58d873cf23f432ddbc2a34a0ce44aa5a3b17c2c45e1f9633b9e631a | 1973d93efaec37360d00a47f8f07356275a0485ff281915a97ac590686dd5690 |
| simple_vote/weak_labels.csv | 25748e4d29407bfa595aa9c36e2f8886acd97bcab5553401ed974c4379ea1640 | 7d1a5ea38b724e946a4049b8f428e09eb66b609d30268e83d115532215a57113 |

</details>
