# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2385 | 353 |
| LF 覆盖 | 11240 → 11003 | 1622 → 1607 |
| LF 新增 / 丢失覆盖 | 238 / 475 | 49 / 64 |
| 聚合输出 | 10874 → 10566 | 1570 → 1537 |
| 新增 / 丢失输出 | 428 / 736 | 74 / 107 |
| 预测变化样本 | 1303 | 198 |
| 类别翻转 | 139 | 17 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 672 | 82 → 113 |
| 概率变化样本 | 1455 | 229 |
| 最大概率差的均值 | 0.056290 | 0.060173 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 79.51% |
| 全量 Macro-F1 | 75.82% | 79.81% |

验证集：修复 61 · 退化 81 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 424 | 53 |
| lf_pos_lexicon_net | 939 | 136 |
| lf_neg_room_comfort_lb | 591 | 90 |
| lf_neg_staff_attitude_lb | 448 | 58 |
| lf_neg_value_star_rating | 497 | 84 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | c7ed2daef9bac23446115a0796084bdffa43daaad6900e7199da9b31919b9546 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 7de9a48b54d0f2594f7d81313b9f5be37db83a3c72b17610c66b2553f2d1ecfc |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | e0db905484266dd91799973efb84ecdf9d55bd4dea5d7cd0aa7906c53ec097a4 |

</details>
