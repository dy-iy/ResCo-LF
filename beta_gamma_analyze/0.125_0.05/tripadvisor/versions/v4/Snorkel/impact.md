# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1571 | 221 |
| LF 覆盖 | 11003 → 11038 | 1607 → 1607 |
| LF 新增 / 丢失覆盖 | 160 / 125 | 18 / 18 |
| 聚合输出 | 11003 → 11038 | 1607 → 1607 |
| 新增 / 丢失输出 | 160 / 125 | 18 / 18 |
| 预测变化样本 | 405 | 55 |
| 类别翻转 | 120 | 19 |
| 投票未变但聚合预测变化 | 31 | 4 |
| LF 冲突 | 672 → 889 | 113 → 134 |
| 概率变化样本 | 6739 | 1004 |
| 最大概率差的均值 | 0.029974 | 0.030015 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.19% | 82.02% |
| 全量 Macro-F1 | 80.71% | 81.89% |

验证集：修复 22 · 退化 25 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 215 | 37 |
| lf_neg_dirty_facility_pattern | 896 | 119 |
| lf_neg_contrast_tail_lb | 412 | 59 |
| lf_neg_multi_complaint_density | 295 | 51 |
| lf_neg_food_amenity_lb | 280 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1c1802c971bd8d1cdcbde0e784e3183c7802c6b85558db5d014e52275073684c | 3d95514534326e1b26cbc7a4e2ce5c1ea2d7dca615d57586217c34d37f2d6255 |
| results/lf_votes.csv | 7de9a48b54d0f2594f7d81313b9f5be37db83a3c72b17610c66b2553f2d1ecfc | 2d0a96e8a3177b935d07bf21f980fa3922e898b6f90d9b9c25118396f16775a5 |
| Snorkel/weak_labels.csv | 6650170fac2e940a9e491d9aa6f439e0529857b8c1410ce4e7835ce16d7f962f | 2b80ed366e7c9199928987799fdc8cf0d71504e4a9f1834c88b096d18936ceb8 |

</details>
