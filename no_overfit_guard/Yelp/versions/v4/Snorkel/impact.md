# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 11083 | 1474 |
| LF 覆盖 | 20447 → 22124 | 2636 → 2845 |
| LF 新增 / 丢失覆盖 | 1716 / 39 | 214 / 5 |
| 聚合输出 | 20447 → 22124 | 2636 → 2845 |
| 新增 / 丢失输出 | 1716 / 39 | 214 / 5 |
| 预测变化样本 | 2316 | 294 |
| 类别翻转 | 561 | 75 |
| 投票未变但聚合预测变化 | 134 | 21 |
| LF 冲突 | 1473 → 2081 | 180 → 267 |
| 概率变化样本 | 17943 | 2282 |
| 最大概率差的均值 | 0.054729 | 0.054082 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.53% | 66.79% |
| 全量 Macro-F1 | 71.61% | 75.96% |

验证集：修复 230 · 退化 30 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 1183 | 165 |
| lf_pattern_neg_faint_praise | 2763 | 374 |
| lf_lex_neg_letdown_final | 4351 | 512 |
| lf_structural_pos_exclaim_return | 4238 | 621 |
| lf_lex_neg_service_billing | 1205 | 167 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 97b453f03c491f1ba79f4ecf545a611f1d4b34a33028d5d06ad8d4c580a6ba38 | ac06cbce1f82c17b74be7ecb264eb7d106b1df83380ff26f38d11651f6c8e73f |
| results/lf_votes.csv | 6b1d9bd6415d1c54842e193212ba885f9128394885b43d5ea16d1039ed3a87a2 | bbb8c4b888ea47bdbbcaee5680be8befa3f0ec142d7e8a4f114f088d365bd0b2 |
| Snorkel/weak_labels.csv | 7883514f1a3bd905a572239567fb7160e59d85b38848c85c6f896f0a9be1cd27 | 0f145233b4addc4933621d3af285916c848ba1430fabbcc366a6dbb66578f053 |

</details>
