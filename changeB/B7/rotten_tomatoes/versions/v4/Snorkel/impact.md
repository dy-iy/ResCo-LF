# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1622 | 247 |
| LF 覆盖 | 2551 → 3241 | 293 → 399 |
| LF 新增 / 丢失覆盖 | 740 / 50 | 118 / 12 |
| 聚合输出 | 2551 → 3241 | 293 → 399 |
| 新增 / 丢失输出 | 740 / 50 | 118 / 12 |
| 预测变化样本 | 822 | 133 |
| 类别翻转 | 32 | 3 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 43 → 112 | 4 → 12 |
| 概率变化样本 | 3092 | 388 |
| 最大概率差的均值 | 0.057317 | 0.066463 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.38% | 32.11% |
| 全量 Macro-F1 | 35.82% | 46.11% |

验证集：修复 97 · 退化 4 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 17 | 3 |
| lf_pos_lexicon_balance | 89 | 16 |
| lf_neg_quality_negation | 2 | 4 |
| lf_new_neg_defect_lexicon | 808 | 98 |
| lf_new_pos_warmth_lexicon | 642 | 104 |
| lf_new_neg_short_verdict | 81 | 16 |
| lf_new_pos_recommend_pattern | 142 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c0531f749bd43c07c6ce70cfe116ee8da9540832c9f6587e2845ea88d5d65afd | 8e44803e82bb9e98e7fc481d2d7d5a79f70b63c75bdc17634552db786cf70a40 |
| results/lf_votes.csv | 139fcc3dc8d5ef54ff10a9571c4ce5acd01240330a5347f65cc24f215acd5dcf | 7cfe992546f2ab67ed401bc2cbf9eaee10422c8057e95a0ba6f0ec68d03aaf58 |
| Snorkel/weak_labels.csv | 6642f0687a73dbcfd9aad31b21c0948aa321ccd73c0134def9a563186b258399 | 1e0a05d6dc35881bc12460356852f84fd82d59c3599f0a10490e11ad24c15d6a |

</details>
