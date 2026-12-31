# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2035 | 263 |
| LF 覆盖 | 6190 → 6766 | 846 → 923 |
| LF 新增 / 丢失覆盖 | 582 / 6 | 80 / 3 |
| 聚合输出 | 6175 → 6752 | 845 → 923 |
| 新增 / 丢失输出 | 589 / 12 | 81 / 3 |
| 预测变化样本 | 601 | 84 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 26 | 1 → 0 |
| 概率变化样本 | 603 | 84 |
| 最大概率差的均值 | 0.026553 | 0.026217 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.56% | 57.62% |
| 全量 Macro-F1 | 78.59% | 82.97% |

验证集：修复 81 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_google_search_pitch | 22 | 4 |
| lf_experience_ownership_statement | 1057 | 121 |
| lf_agreement_endorsement_reply | 591 | 88 |
| lf_spec_comparison_discussion | 314 | 53 |
| lf_reasoned_verdict_lexicon | 310 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 720a62f033a9701f0cd6c59836747d266e2163f37eef08174db3c2823355b89c | 698ff3752418b60ca2059e48512a518e65da6bfb1120d40d3422b9cd11ddb4eb |
| results/lf_votes.csv | 4931b0371c0bf35fc7a8fbb9abe0fcdcb6e1a19fa01e156cd9b59f55e0a31cf3 | a278b9ba843ff1c2304ccff26727b02b936a12797070864a7a150700ce353fc2 |
| simple_vote/weak_labels.csv | e07bc1b60a743e96952e81dd4bb086167f1a220befe144a5f8a1dcaf685e5cf0 | 4cf4204aeb055e6965f2376a1b6861612f5b68a2b56b95ebec9a2644e1484ed8 |

</details>
