# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 217 | 27 |
| LF 覆盖 | 3227 → 3211 | 396 → 397 |
| LF 新增 / 丢失覆盖 | 28 / 44 | 6 / 5 |
| 聚合输出 | 3126 → 3116 | 383 → 386 |
| 新增 / 丢失输出 | 42 / 52 | 9 / 6 |
| 预测变化样本 | 95 | 15 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 155 → 151 | 18 → 15 |
| 概率变化样本 | 99 | 16 |
| 最大概率差的均值 | 0.005112 | 0.007355 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.61% | 31.17% |
| 全量 Macro-F1 | 44.81% | 45.58% |

验证集：修复 8 · 退化 2 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_acclaim_pattern | 82 | 10 |
| lf_neg_miss_copout_pattern | 37 | 4 |
| lf_pos_warmth_craft_lexicon | 70 | 7 |
| lf_neg_no_redeeming_waste | 30 | 4 |
| lf_neg_dismissal_pattern | 0 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9282c65bfadf6ea56e3ebe094284f3da8f8bec7b80b10e6242a8d17c8f02ffb6 | 69b392c31ac6a18b3e340f5034b5454aa73e684986985b84b1f4b3363c5211dc |
| results/lf_votes.csv | 478dbed2191cac247f676acd4f03831c4efe902a0e688ff361d0d3e5ef32cdb0 | 05d975bce8366b2f5bd071101e1c068ef56e19fe8de7da12919bcb63f97be8f0 |
| simple_vote/weak_labels.csv | 217f6e4de6d00a3812dca51f3ba2b2f440be4a7efa8c4f04bff7bcc90ed5a093 | 03e37b42c5f4dcdbf168daeaf4db680cc09fde83ca0a61ab4bdae82fb8a4dd8b |

</details>
