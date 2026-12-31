# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10784 | 1365 |
| LF 覆盖 | 49972 → 51807 | 6219 → 6545 |
| LF 新增 / 丢失覆盖 | 2637 / 802 | 400 / 74 |
| 聚合输出 | 49972 → 51807 | 6219 → 6545 |
| 新增 / 丢失输出 | 2637 / 802 | 400 / 74 |
| 预测变化样本 | 4298 | 580 |
| 类别翻转 | 859 | 106 |
| 投票未变但聚合预测变化 | 458 | 49 |
| LF 冲突 | 3541 → 3185 | 373 → 337 |
| 概率变化样本 | 52593 | 6617 |
| 最大概率差的均值 | 0.067192 | 0.072958 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.95% | 48.43% |
| 全量 Macro-F1 | 60.43% | 62.65% |

验证集：修复 387 · 退化 90 · 新增误标 107


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1689 | 176 |
| lf_world_disaster_casualties | 1184 | 138 |
| lf_biz_energy_oil_companies | 2801 | 233 |
| lf_world_diplomacy_state | 4913 | 758 |
| lf_biz_fda_drug_safety | 415 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d1eef50ded29bbe7681fe0d3a6770f519de9695369f80b7c0c608bbc3016cbb6 | 6a16881461fc2f56d2150073e8461bd22b8ebea82c08e92ea3cb406b6e6cdd45 |
| results/lf_votes.csv | 8a8702a6b5bf803baa35a0d39a41f0f63c5b4b9eb80eed72a9979c346cf773d3 | 03420eaf096cfae1c830488d0f72b589b7bf29464b402421b460124af02f1aeb |
| Snorkel/weak_labels.csv | 23d95bf4f8ef2c1410ac303375d59d4ebac235fd702f036442c7c23b7a4c572a | ecc6815fab15f8e8d85580061b7a67926ec475a4d4aaec35a6a3515d4f37eea6 |

</details>
