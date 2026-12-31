# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1086 | 176 |
| LF 覆盖 | 10816 → 10932 | 1582 → 1601 |
| LF 新增 / 丢失覆盖 | 116 / 0 | 19 / 0 |
| 聚合输出 | 10289 → 10360 | 1511 → 1527 |
| 新增 / 丢失输出 | 201 / 130 | 37 / 21 |
| 预测变化样本 | 342 | 60 |
| 类别翻转 | 11 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1265 → 1567 | 188 → 231 |
| 概率变化样本 | 638 | 108 |
| 最大概率差的均值 | 0.015534 | 0.017144 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.74% | 78.52% |
| 全量 Macro-F1 | 81.41% | 81.31% |

验证集：修复 16 · 退化 20 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_booking_charge_conflict | 554 | 96 |
| lf_neg_strong_lexicon_balance | 341 | 54 |
| lf_neg_noise_parking_disturbance | 276 | 45 |
| lf_neg_star_expectation_gap | 100 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d7ecefd18667857a00e63f3ba5fd24f402779e5d412a0f92b452c14ecae79be9 | 3cb833aa72368f799478b344a1271d099565bfabe55bfa842d14b7c727c6f155 |
| results/lf_votes.csv | b458d1b17cb0a352a251c99244e67e8e4d9912b494f3e6c7ccd10164e838a0bc | 0ec5dde20173a3a7253be052bc886918f2f332bd86f6d22bd651bfebf34fb99f |
| simple_vote/weak_labels.csv | 66d808f17e9be3904a4470955989b1f45797a7df327c174e2527df0b300e3287 | 77ad61138bd79e8a93abdaea679a534c7d317fbe01fe5fc1008feca6f055812b |

</details>
