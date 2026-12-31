# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10400 | 1526 |
| LF 覆盖 | 8812 → 11045 | 1301 → 1612 |
| LF 新增 / 丢失覆盖 | 2277 / 44 | 312 / 1 |
| 聚合输出 | 8632 → 10846 | 1279 → 1582 |
| 新增 / 丢失输出 | 2392 / 178 | 322 / 19 |
| 预测变化样本 | 2579 | 343 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 262 → 517 | 32 → 75 |
| 概率变化样本 | 2716 | 368 |
| 最大概率差的均值 | 0.099335 | 0.094736 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.05% | 82.30% |
| 全量 Macro-F1 | 68.13% | 77.38% |

验证集：修复 288 · 退化 9 · 新增误标 36


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommend_or_return | 1557 | 232 |
| lf_neg_mixed_tail_lexbal | 497 | 79 |
| lf_neg_broad_lexbal | 496 | 68 |
| lf_pos_experience_lexbal | 9567 | 1402 |
| lf_neg_facility_service_pattern | 267 | 50 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 67e1b0b0561d6b3b9032d6a2001753956a14ba4b63fa0c56dbeb7a3ad17c5fbd | 6493e00d1850c1d05fe7d3e36ee4dd3ffa2915dc99f626e219b3f8d703c220af |
| results/lf_votes.csv | 18d20241fcb664d934f886cb0f5c0d83f42a001a5dceb65f6f81fce737a540f8 | 98abd73b1096f6ec203730b060c511c97115e77f09f622fe1e56bc7399b10bd8 |
| simple_vote/weak_labels.csv | 386ec088fed8740e4f1d8c923c787778b1bbf938e670c5353a4faa055ce266b8 | 06a4348158efe17a7ab63aa36d928fac3807a972b619950ce4b9219919c06eeb |

</details>
