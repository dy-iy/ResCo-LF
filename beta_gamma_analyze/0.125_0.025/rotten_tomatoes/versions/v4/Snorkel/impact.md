# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1012 | 123 |
| LF 覆盖 | 2988 → 3258 | 368 → 403 |
| LF 新增 / 丢失覆盖 | 284 / 14 | 35 / 0 |
| 聚合输出 | 2988 → 3258 | 368 → 403 |
| 新增 / 丢失输出 | 284 / 14 | 35 / 0 |
| 预测变化样本 | 369 | 46 |
| 类别翻转 | 71 | 11 |
| 投票未变但聚合预测变化 | 17 | 2 |
| LF 冲突 | 102 → 157 | 10 → 18 |
| 概率变化样本 | 3026 | 375 |
| 最大概率差的均值 | 0.046385 | 0.047666 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.23% | 30.42% |
| 全量 Macro-F1 | 38.85% | 43.21% |

验证集：修复 37 · 退化 3 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_neg_mild_derivative | 377 | 50 |
| lf_neg_deficit_lacks | 209 | 21 |
| lf_pos_turn_tail_balance | 204 | 29 |
| lf_neg_promise_unfulfilled | 54 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 45b8f7e1aff67277c53a206b948aed531e4825932bb8b49813071e1d17083687 | 6b9fd1d2f89b7a69ca62591efa847ef401c8f6d322290e26dfc5df2c3e74f89b |
| results/lf_votes.csv | 92041c37021b59c7ed4c18aea4a46a421f064e6134732d9e23b6ccdd0eb64b01 | f1bfdd2fe09c4151f8a4c630fff21f28599683d9ad99e20582a6e457b4018fd7 |
| Snorkel/weak_labels.csv | bb258d24ca806b4f6e0ef8994b5b95de627f41a1d13a1d52df14336db29291e8 | 9309e6feb164b4569e8e110c9e66150dc17a88790fb6e0a596efab08d8b9c74a |

</details>
