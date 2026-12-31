# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2166 | 235 |
| LF 覆盖 | 2596 → 3177 | 300 → 358 |
| LF 新增 / 丢失覆盖 | 581 / 0 | 58 / 0 |
| 聚合输出 | 2593 → 3160 | 299 → 356 |
| 新增 / 丢失输出 | 579 / 12 | 58 / 1 |
| 预测变化样本 | 591 | 59 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 34 | 2 → 5 |
| 概率变化样本 | 605 | 62 |
| 最大概率差的均值 | 0.064971 | 0.060200 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.40% | 70.80% |
| 全量 Macro-F1 | 82.84% | 88.55% |

验证集：修复 58 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_address_no_promo_ham | 1115 | 114 |
| lf_casual_contraction_no_promo_ham | 846 | 86 |
| lf_ring_call_now_spam | 264 | 31 |
| lf_casual_lex_balance_ham | 1058 | 115 |
| lf_high_pressure_digit_promo_spam | 173 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 463f70956b11155e5d67e5620af5eeda4493a2d22af31bb001eb4c9dd79a231e | 179a91dd97ba0b36814e084080fdd2aa07f1d19f1b3bd22531b26b1667756381 |
| results/lf_votes.csv | d78a22607fec78e95e5cc52c1bbcb3d738ab1ffe48e95acb69caa1fc604b7fc5 | 7b0adbfdabd931362201ff5e2fab4a52aa1ed733b3657a245b231e63a8b4112c |
| simple_vote/weak_labels.csv | 0480482b0168ebcab33a2f6781fd606d4b781601688cd6824e20d51fc703a230 | 09c4d34241fec03641fda6ab355174db38fe4cf7de989e72d6e7edba1a0e8ed4 |

</details>
