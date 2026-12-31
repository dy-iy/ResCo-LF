# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1571 | 221 |
| LF 覆盖 | 11003 → 11038 | 1607 → 1607 |
| LF 新增 / 丢失覆盖 | 160 / 125 | 18 / 18 |
| 聚合输出 | 10566 → 10514 | 1537 → 1524 |
| 新增 / 丢失输出 | 253 / 305 | 31 / 44 |
| 预测变化样本 | 569 | 79 |
| 类别翻转 | 11 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 672 → 889 | 113 → 134 |
| 概率变化样本 | 688 | 98 |
| 最大概率差的均值 | 0.022673 | 0.023401 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.51% | 78.69% |
| 全量 Macro-F1 | 79.81% | 81.14% |

验证集：修复 24 · 退化 39 · 新增误标 11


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
| simple_vote/metrics.json | c7ed2daef9bac23446115a0796084bdffa43daaad6900e7199da9b31919b9546 | ee90ffeba4c7e2e26ef624fa3aa341e1ced7191e714614a4cb76b43f681d19f6 |
| results/lf_votes.csv | 7de9a48b54d0f2594f7d81313b9f5be37db83a3c72b17610c66b2553f2d1ecfc | 2d0a96e8a3177b935d07bf21f980fa3922e898b6f90d9b9c25118396f16775a5 |
| simple_vote/weak_labels.csv | e0db905484266dd91799973efb84ecdf9d55bd4dea5d7cd0aa7906c53ec097a4 | 0ee8c408e4496613c55d62097f8f5673a520d4b4deec1a72fb49d13d553e4ea6 |

</details>
