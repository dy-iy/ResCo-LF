# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4448 | 604 |
| LF 覆盖 | 13116 → 13385 | 1650 → 1693 |
| LF 新增 / 丢失覆盖 | 520 / 251 | 84 / 41 |
| 聚合输出 | 12705 → 12977 | 1603 → 1636 |
| 新增 / 丢失输出 | 690 / 418 | 98 / 65 |
| 预测变化样本 | 1157 | 171 |
| 类别翻转 | 49 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 988 → 1055 | 136 → 145 |
| 概率变化样本 | 1423 | 207 |
| 最大概率差的均值 | 0.029366 | 0.034741 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.48% | 58.20% |
| 全量 Macro-F1 | 66.84% | 70.00% |

验证集：修复 92 · 退化 24 · 新增误标 14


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
| simple_vote/metrics.json | f9b84a71fa7da2da627ca0a6d8ac05c63e27eec6c2d03c2f0ca6c42642065b71 | 2c2d2ef4d362e2a5e32c4e640a86b3d3386446522dd408d45808a20f4261e6c2 |
| results/lf_votes.csv | 92727ce68c0281edfc141acbfdc3a387ce4f9d137d67f226b9d26090e7918c69 | ea6634a3efb536893ee7b6cb2aa3d16075e85fed28a4aea209c70bf0e282877d |
| simple_vote/weak_labels.csv | 28dad8000688da360f469dfdb65899f06899053ba2d0afb47eecd978b30af4c3 | f337a24cf46ef22a0c6a24d976ea8989bc88786a6d40cfa662c6a823403bcd4a |

</details>
