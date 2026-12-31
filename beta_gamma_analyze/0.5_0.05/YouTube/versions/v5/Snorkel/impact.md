# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 277 | 40 |
| LF 覆盖 | 1105 → 1140 | 94 → 100 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 6 / 0 |
| 聚合输出 | 1105 → 1140 | 94 → 100 |
| 新增 / 丢失输出 | 35 / 0 | 6 / 0 |
| 预测变化样本 | 41 | 6 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 31 → 42 | 4 → 5 |
| 概率变化样本 | 815 | 73 |
| 最大概率差的均值 | 0.021785 | 0.034370 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.00% | 80.00% |
| 全量 Macro-F1 | 84.24% | 87.33% |

验证集：修复 6 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | 32a1c7cff25c7e37bd733a90a23085086f8fd73b1a1bd8801ec2bde51dd0564e | c13441308c7a1b4c4d707eac6873f8b54a396244ae201ddd897da292cb88a377 |
| results/lf_votes.csv | 4d0f517c0c9b6fc112cfd405a1731c637ace41990c0a7c5db9cbc54bad4ae119 | 43a999a8335404932b1145c84fbb914758bf3124cbcb467ba89d33c4aca451c5 |
| Snorkel/weak_labels.csv | e735ad12dd08aea4fc04eb0a4a950127c1b5347ffe990f57a573c3ae81e18a5c | 5ed616755e25009605788852d7aa4169335895c3dcab2a5c7142107b3d1bd039 |

</details>
