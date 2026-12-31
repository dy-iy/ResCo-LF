# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1781 | 190 |
| LF 覆盖 | 1574 → 2546 | 184 → 278 |
| LF 新增 / 丢失覆盖 | 972 / 0 | 94 / 0 |
| 聚合输出 | 1574 → 2546 | 184 → 278 |
| 新增 / 丢失输出 | 972 / 0 | 94 / 0 |
| 预测变化样本 | 973 | 94 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 25 | 1 → 1 |
| 概率变化样本 | 2151 | 224 |
| 最大概率差的均值 | 0.033364 | 0.028877 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 48.60% |
| 全量 Macro-F1 | 43.65% | 54.06% |

验证集：修复 93 · 退化 0 · 新增误标 1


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
| Snorkel/metrics.json | 59d018766358665610f13395e70d6b1759873ad1bd99b78ba4da294cd9172da8 | e42342cfc0afa32be3ab52c00491ed2528a41f28ecb9a8e95109b42c3a50d4b6 |
| results/lf_votes.csv | 8f1d56884c653365b15f982a3cd7ac9f0e8068bbac1b5e475715d06a17624b90 | f8e39cb89919ef9416fcb5402a41d60a8e4fb980d313e17dbeab9feba7795661 |
| Snorkel/weak_labels.csv | 77df0304e747fcc26405c59c3393caaaac1595a21f34d7293597b14a0ddc7feb | 1bf3f9abd18abe5a5eacc3896bf4da143ab5950063891aed1b04954490b13f66 |

</details>
