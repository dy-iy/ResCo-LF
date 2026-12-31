# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 11083 | 1474 |
| LF 覆盖 | 20447 → 22124 | 2636 → 2845 |
| LF 新增 / 丢失覆盖 | 1716 / 39 | 214 / 5 |
| 聚合输出 | 19817 → 21372 | 2556 → 2742 |
| 新增 / 丢失输出 | 1988 / 433 | 242 / 56 |
| 预测变化样本 | 2492 | 308 |
| 类别翻转 | 71 | 10 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1473 → 2081 | 180 → 267 |
| 概率变化样本 | 3181 | 403 |
| 最大概率差的均值 | 0.041650 | 0.041377 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.50% | 65.61% |
| 全量 Macro-F1 | 71.28% | 75.70% |

验证集：修复 218 · 退化 24 · 新增误标 34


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
| simple_vote/metrics.json | 0e17e4c2fa7733b4a5192022bee8fce3b2e9c674d482af104be004db88e3b9af | 6697f37e79d4813a3406f1c73c2ac779e07ec24126a059166a32b323b6db57ba |
| results/lf_votes.csv | 6b1d9bd6415d1c54842e193212ba885f9128394885b43d5ea16d1039ed3a87a2 | bbb8c4b888ea47bdbbcaee5680be8befa3f0ec142d7e8a4f114f088d365bd0b2 |
| simple_vote/weak_labels.csv | 19fc0a769ee82cd14480b52fd497a413fcbcac0a912bdcf73971720285871597 | 2f89e7f287411e35dd54f2a29c6f4183847684bf5efd0301867639a4d7bde0cb |

</details>
