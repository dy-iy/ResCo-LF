# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1086 | 171 |
| LF 覆盖 | 5668 → 6036 | 833 → 869 |
| LF 新增 / 丢失覆盖 | 420 / 52 | 44 / 8 |
| 聚合输出 | 5480 → 5795 | 812 → 833 |
| 新增 / 丢失输出 | 462 / 147 | 48 / 27 |
| 预测变化样本 | 611 | 75 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 249 → 330 | 31 → 55 |
| 概率变化样本 | 652 | 85 |
| 最大概率差的均值 | 0.032773 | 0.027644 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.29% | 40.53% |
| 全量 Macro-F1 | 53.68% | 55.13% |

验证集：修复 36 · 退化 13 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_research_lex | 123 | 21 |
| lf_scitech_internet_media | 471 | 82 |
| lf_business_jobs_pay | 424 | 60 |
| lf_world_intl_orgs | 44 | 7 |
| lf_world_officials_safety | 62 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a31d2f0011bb4f091c56e33d821711ddbc217c6e4692c97c7bb4a803bd47f3ad | dfd28ba4ad389f4d79bf3bfd4c9d5d244fa3bfe384086cfdcf0f295884f14b7c |
| results/lf_votes.csv | 6dc6e7aecdc4007b0188cd51f02d062bf38e008854381aacffe613e750bf20ec | eaef8db0c0c00ac845f6cf905bd7d51c5097532ef78983e1f42fbfa40e91acab |
| simple_vote/weak_labels.csv | a6f8746f31ca2bac4a7c686abab28e4bf39204b7b9d2d2a7e0c2aeaaeef7ec85 | 26b9194093b1419480b37e26fc3cbd41ee58087c3796f1b36fc22020603a1c52 |

</details>
