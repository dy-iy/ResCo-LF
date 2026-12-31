# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2250 | 299 |
| LF 覆盖 | 4359 → 5380 | 590 → 734 |
| LF 新增 / 丢失覆盖 | 1021 / 0 | 144 / 0 |
| 聚合输出 | 4343 → 5360 | 589 → 733 |
| 新增 / 丢失输出 | 1022 / 5 | 144 / 0 |
| 预测变化样本 | 1027 | 144 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 24 | 1 → 1 |
| 概率变化样本 | 1029 | 144 |
| 最大概率差的均值 | 0.045404 | 0.044944 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.64% | 45.63% |
| 全量 Macro-F1 | 70.20% | 76.69% |

验证集：修复 144 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_obfuscated_promo_spam | 20 | 3 |
| lf_owner_experience_non_spam | 1052 | 127 |
| lf_negation_correction_non_spam | 510 | 74 |
| lf_identification_assertion_non_spam | 245 | 42 |
| lf_evaluative_contrast_lexicon_non_spam | 592 | 67 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0405df813b83f212b60cae678914f66188834f831afd0981d48613b373d5af2a | f9247c1acdf17707ff12a63f8ad35348374771687ae7c5bd2fb60360a6c788f5 |
| results/lf_votes.csv | acf0dc5c3b2e8fd33e93c3215ae59141ca55fe9addb4fbbf7d8bc7ed810918c2 | 87cf2b1ef41d9c3e02cc26d5c6d2114ec3df502bfcbcd2215b2bf9040e39323b |
| simple_vote/weak_labels.csv | 754f08e17f95340471ea24025a655a4eae471a441a12132ca0bf8d073c194162 | 95ea947f1b7e2edbfe99852e900a3ad86105f35eb5561baadd959482fe113669 |

</details>
