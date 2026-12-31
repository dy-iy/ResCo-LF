# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7941 | 1164 |
| LF 覆盖 | 10932 → 11282 | 1601 → 1652 |
| LF 新增 / 丢失覆盖 | 405 / 55 | 57 / 6 |
| 聚合输出 | 10360 → 10725 | 1527 → 1567 |
| 新增 / 丢失输出 | 700 / 335 | 95 / 55 |
| 预测变化样本 | 1062 | 154 |
| 类别翻转 | 27 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1567 → 2291 | 231 → 337 |
| 概率变化样本 | 2440 | 362 |
| 最大概率差的均值 | 0.052086 | 0.053527 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.52% | 79.95% |
| 全量 Macro-F1 | 81.31% | 82.20% |

验证集：修复 65 · 退化 39 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_tail_balance | 607 | 94 |
| lf_neg_contrast_lexicon_balance | 638 | 98 |
| lf_neg_room_deterioration_noise | 1762 | 259 |
| lf_neg_reservation_failure_evidence | 260 | 37 |
| lf_pos_location_comfort_tail_v2 | 6152 | 906 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3cb833aa72368f799478b344a1271d099565bfabe55bfa842d14b7c727c6f155 | 50a4db4c1a519327900b0181f2afbac847f6cc74df1d19fe6460a1ec1da647bc |
| results/lf_votes.csv | 0ec5dde20173a3a7253be052bc886918f2f332bd86f6d22bd651bfebf34fb99f | ac7be1a84e055c13587c4cdfd07eb265e19ab0938b5578e2cacd590c93607e6d |
| simple_vote/weak_labels.csv | 77ad61138bd79e8a93abdaea679a534c7d317fbe01fe5fc1008feca6f055812b | db05a54016824601b1226d748d117730d8643641a72e8e19fb85591cc82956f9 |

</details>
