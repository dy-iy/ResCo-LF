# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 278 | 41 |
| LF 覆盖 | 2890 → 2845 | 355 → 339 |
| LF 新增 / 丢失覆盖 | 41 / 86 | 2 / 18 |
| 聚合输出 | 2838 → 2796 | 348 → 333 |
| 新增 / 丢失输出 | 50 / 92 | 3 / 18 |
| 预测变化样本 | 144 | 21 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 89 → 81 | 13 → 12 |
| 概率变化样本 | 149 | 23 |
| 最大概率差的均值 | 0.008468 | 0.010016 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.23% | 26.67% |
| 全量 Macro-F1 | 40.47% | 40.17% |

验证集：修复 2 · 退化 8 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 18 | 5 |
| lf_negative_falls_short | 1 | 1 |
| lf_pos_lexicon_balance | 134 | 25 |
| lf_pos_endorsement_pattern | 134 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c765057c7ca6161fdbf01cf9b6aaca304706187fa90d68c21fbffbdb603920e | 62b46c28de30111ef3cda4f5d479b3533a3ebe8e4a63d7de1a43f88b8c2d9d8c |
| results/lf_votes.csv | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 | dc98b3a11209172bd9d2f3f5dfff7a5420d2f353a2ce7f410d2845d37fcbd9a3 |
| simple_vote/weak_labels.csv | 8af5263cccc94e977a040145be1dc005c17111ef8941592fc6305e2860b2fa04 | b96f5e1a4a4ed37e5321296e081628928d4285359fd099efe7018aedca9e6419 |

</details>
