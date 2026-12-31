# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 277 | 40 |
| LF 覆盖 | 1105 → 1140 | 94 → 100 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 6 / 0 |
| 聚合输出 | 1088 → 1119 | 93 → 100 |
| 新增 / 丢失输出 | 35 / 4 | 7 / 0 |
| 预测变化样本 | 40 | 7 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 31 → 42 | 4 → 5 |
| 概率变化样本 | 46 | 11 |
| 最大概率差的均值 | 0.013049 | 0.030417 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.67% | 82.50% |
| 全量 Macro-F1 | 86.48% | 90.08% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_domain_cta_visit_spam | 139 | 17 |
| lf_song_opinion_context_ham | 138 | 22 |
| lf_music_memory_attachment_ham | 17 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9141fb8e6307ff128a7915c8cd33e047d8b3b2d18187b021876c932a07730f83 | 98d8208d38aa74dacf843bdda13c7efde7c2c63beba9da301c088f04e8bba9ff |
| results/lf_votes.csv | 4d0f517c0c9b6fc112cfd405a1731c637ace41990c0a7c5db9cbc54bad4ae119 | 43a999a8335404932b1145c84fbb914758bf3124cbcb467ba89d33c4aca451c5 |
| simple_vote/weak_labels.csv | 41f0daeec437498747fabf9fc2c46460118f839db6edcedaac6928db4a37ad22 | 128aacc2c0d0183799fd41cec1f37b88204cc8ba845e8efe6ecf3535240ee1e1 |

</details>
