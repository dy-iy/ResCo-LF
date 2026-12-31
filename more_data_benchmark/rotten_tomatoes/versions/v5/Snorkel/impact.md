# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 217 | 27 |
| LF 覆盖 | 3227 → 3211 | 396 → 397 |
| LF 新增 / 丢失覆盖 | 28 / 44 | 6 / 5 |
| 聚合输出 | 3227 → 3211 | 396 → 397 |
| 新增 / 丢失输出 | 28 / 44 | 6 / 5 |
| 预测变化样本 | 77 | 12 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 155 → 151 | 18 → 15 |
| 概率变化样本 | 2358 | 298 |
| 最大概率差的均值 | 0.005614 | 0.006172 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.27% | 31.74% |
| 全量 Macro-F1 | 45.43% | 46.12% |

验证集：修复 7 · 退化 2 · 新增误标 0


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
| Snorkel/metrics.json | 5f6fab34a786b6ead3c6c3157095f1e22455feb83db9872db16c755ca09d3e03 | 6ee734745c98a187499d580fb3e48b43bac3d2016fc271c81bcc9b8778eb92f1 |
| results/lf_votes.csv | 478dbed2191cac247f676acd4f03831c4efe902a0e688ff361d0d3e5ef32cdb0 | 05d975bce8366b2f5bd071101e1c068ef56e19fe8de7da12919bcb63f97be8f0 |
| Snorkel/weak_labels.csv | cd6fe16aed39ad99a0c030a1d9436a91d255e4b3f616dbc8d85db62d32422112 | a4f0d9ab3f11aaee5a88c9e4bcdf202b09562fa2715fd4a2415dd91d54c5e40d |

</details>
