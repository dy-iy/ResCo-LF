# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1781 | 190 |
| LF 覆盖 | 1574 → 2546 | 184 → 278 |
| LF 新增 / 丢失覆盖 | 972 / 0 | 94 / 0 |
| 聚合输出 | 1569 → 2531 | 183 → 278 |
| 新增 / 丢失输出 | 973 / 11 | 95 / 0 |
| 预测变化样本 | 984 | 95 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 25 | 1 → 1 |
| 概率变化样本 | 986 | 95 |
| 最大概率差的均值 | 0.107599 | 0.094333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.40% | 55.00% |
| 全量 Macro-F1 | 66.72% | 77.41% |

验证集：修复 93 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_lexicon_balance | 1526 | 165 |
| lf_anonymized_placeholder_ham | 86 | 13 |
| lf_personal_question_no_promo_ham | 496 | 47 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c9c18a973e10da216b073407f0eaaba48333ae88b39f1084262e75f2c3e1e449 | 3e1a5397463e1cf8b019713cf0f1a5d0be84730efe771f6a6a59bd5606507152 |
| results/lf_votes.csv | 8f1d56884c653365b15f982a3cd7ac9f0e8068bbac1b5e475715d06a17624b90 | f8e39cb89919ef9416fcb5402a41d60a8e4fb980d313e17dbeab9feba7795661 |
| simple_vote/weak_labels.csv | cfa00ea88b096b29a93b24fade5acfcb2b948a807dd2c08b640c1b2dec4e5ac6 | 2569928121a49dbbaa1c7ac5c93047871c6a0692e4cbe0babdcca00681062b8b |

</details>
