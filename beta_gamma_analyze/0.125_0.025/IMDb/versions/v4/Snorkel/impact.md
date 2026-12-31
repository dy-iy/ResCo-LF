# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4448 | 604 |
| LF 覆盖 | 13116 → 13385 | 1650 → 1693 |
| LF 新增 / 丢失覆盖 | 520 / 251 | 84 / 41 |
| 聚合输出 | 13116 → 13385 | 1650 → 1693 |
| 新增 / 丢失输出 | 520 / 251 | 84 / 41 |
| 预测变化样本 | 1158 | 174 |
| 类别翻转 | 387 | 49 |
| 投票未变但聚合预测变化 | 83 | 16 |
| LF 冲突 | 988 → 1055 | 136 → 145 |
| 概率变化样本 | 10464 | 1333 |
| 最大概率差的均值 | 0.042108 | 0.047667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.04% | 59.36% |
| 全量 Macro-F1 | 66.74% | 70.53% |

验证集：修复 113 · 退化 30 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 933 | 125 |
| lf_neg_lexicon_disappointment | 1104 | 183 |
| lf_neg_lexicon_boring_craft | 1374 | 192 |
| lf_pos_underrated_gem | 744 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 32b141cd2fc6a0f892107170a278f213ccfa96a188fc6699a66d48e5ce05850c | 661fbb0f752a038220cb6fa8c23f9263d9ef0fb9ec8733ddc56d88522365aa7d |
| results/lf_votes.csv | 92727ce68c0281edfc141acbfdc3a387ce4f9d137d67f226b9d26090e7918c69 | ea6634a3efb536893ee7b6cb2aa3d16075e85fed28a4aea209c70bf0e282877d |
| Snorkel/weak_labels.csv | aa442c6b6e178179cab094d6ecab0d6886e377dbd69c384a515bd5943db5cf65 | 0f2f2747209b48fa2ef42c40cda9909c768f73195898808d9fc9beb48e90c602 |

</details>
