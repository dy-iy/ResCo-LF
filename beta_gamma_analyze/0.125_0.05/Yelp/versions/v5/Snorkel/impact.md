# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7187 | 876 |
| LF 覆盖 | 22235 → 22552 | 2856 → 2901 |
| LF 新增 / 丢失覆盖 | 791 / 474 | 93 / 48 |
| 聚合输出 | 22235 → 22552 | 2856 → 2901 |
| 新增 / 丢失输出 | 791 / 474 | 93 / 48 |
| 预测变化样本 | 2045 | 243 |
| 类别翻转 | 780 | 102 |
| 投票未变但聚合预测变化 | 125 | 20 |
| LF 冲突 | 2114 → 2199 | 273 → 276 |
| 概率变化样本 | 17742 | 2317 |
| 最大概率差的均值 | 0.050623 | 0.049169 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.39% | 67.29% |
| 全量 Macro-F1 | 73.73% | 75.95% |

验证集：修复 137 · 退化 65 · 新增误标 58


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 820 | 122 |
| lf_pos_lexicon_discourse | 1104 | 129 |
| lf_neg_recount_failure_structure | 3615 | 443 |
| lf_neg_disappointed_expectation_balance | 2640 | 315 |
| lf_neg_comparative_go_elsewhere | 965 | 110 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 52cdaa322f50a19ca880a2f527565e22746b62d8b8d72effa39544fc7464121b | 8ed4dc836140364160825d8d64972901154625d3dd8ee8e1bd41f95a1b2b6112 |
| results/lf_votes.csv | ad12ecd7081a2809efd7356c34a8c87417ff66285168158bde5253a0701b5cf3 | 93e4f17687c27012ac05e3c45852036b895faf28e6e5b23bcc724a8ca867c151 |
| Snorkel/weak_labels.csv | f9dab5724d4b5c215642f4e8afa1f8abdf7f85adff0d80f97bfb5fbbb7c0882f | 6f077c6d352c9a8383fb42d28f6af5d2401406017115f4c1eb880e49dc4d730a |

</details>
