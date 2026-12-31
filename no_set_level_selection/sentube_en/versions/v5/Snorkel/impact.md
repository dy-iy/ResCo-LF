# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2250 | 299 |
| LF 覆盖 | 4359 → 5380 | 590 → 734 |
| LF 新增 / 丢失覆盖 | 1021 / 0 | 144 / 0 |
| 聚合输出 | 4359 → 5380 | 590 → 734 |
| 新增 / 丢失输出 | 1021 / 0 | 144 / 0 |
| 预测变化样本 | 1024 | 145 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 24 | 1 → 1 |
| 概率变化样本 | 2648 | 423 |
| 最大概率差的均值 | 0.002291 | 0.002537 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.64% | 44.57% |
| 全量 Macro-F1 | 48.08% | 54.50% |

验证集：修复 143 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 3f8abb33e798197bf1896d2c3a76a16ecd30c2675818e7bb97809380eb78caa9 | b69717dba3d9735d599cfdb5372c40f972ef773e7a87bd20d8836046856f1613 |
| results/lf_votes.csv | acf0dc5c3b2e8fd33e93c3215ae59141ca55fe9addb4fbbf7d8bc7ed810918c2 | 87cf2b1ef41d9c3e02cc26d5c6d2114ec3df502bfcbcd2215b2bf9040e39323b |
| Snorkel/weak_labels.csv | 8cc3f82cb94a47eca14a95fd7b1d7a10c92dc3b176ba7d6817900f4e941898db | c1749b697bec887e068b8a76daffca90cf2dd8bbb0253f1e75aca52c3e8bde06 |

</details>
