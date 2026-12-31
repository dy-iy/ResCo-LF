# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1658 | 187 |
| LF 覆盖 | 2822 → 3258 | 366 → 415 |
| LF 新增 / 丢失覆盖 | 445 / 9 | 50 / 1 |
| 聚合输出 | 2754 → 3179 | 357 → 408 |
| 新增 / 丢失输出 | 473 / 48 | 55 / 4 |
| 预测变化样本 | 522 | 59 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 129 → 164 | 15 → 19 |
| 概率变化样本 | 564 | 61 |
| 最大概率差的均值 | 0.030149 | 0.026463 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.92% | 32.49% |
| 全量 Macro-F1 | 43.08% | 46.59% |

验证集：修复 41 · 退化 3 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_pos_discourse_net_v3 | 1035 | 115 |
| lf_neg_discourse_net_v3 | 389 | 51 |
| lf_pos_recommend_imperative | 85 | 15 |
| lf_neg_negated_merit | 95 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 46abbe5e0a72a5c81309c84470a6c34f5632883055010a6e4858a6fc9eba96ab | 3e01acaed2cf00bd3e77a1e8149eb06bfe92f8e66b7217150e2ad2646122d058 |
| results/lf_votes.csv | 555365c65359c3184ce11364c9cc8ce94b44770542a30f9e06826e03f829756d | 7775e4cfe547cc98e86568c8a6a46d800e53568d3a4a8ac8e3f78c1e53546e79 |
| simple_vote/weak_labels.csv | 68b390133313b1fbe10b6f100516700c2334e2bfb06a1de0e4200042301b2e14 | c49c7999536ef5306d2fe92786065a8a8eef5a61bd0e93ea6e7c2e3c9cd2099b |

</details>
