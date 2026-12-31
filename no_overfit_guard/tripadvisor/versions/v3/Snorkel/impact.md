# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10400 | 1526 |
| LF 覆盖 | 8812 → 11045 | 1301 → 1612 |
| LF 新增 / 丢失覆盖 | 2277 / 44 | 312 / 1 |
| 聚合输出 | 8812 → 11045 | 1301 → 1612 |
| 新增 / 丢失输出 | 2277 / 44 | 312 / 1 |
| 预测变化样本 | 2459 | 339 |
| 类别翻转 | 138 | 26 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 262 → 517 | 32 → 75 |
| 概率变化样本 | 7195 | 1049 |
| 最大概率差的均值 | 0.059816 | 0.059521 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.70% | 82.68% |
| 全量 Macro-F1 | 67.81% | 76.01% |

验证集：修复 288 · 退化 14 · 新增误标 50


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
| Snorkel/metrics.json | 69a10f11b54eec3025e990cf902d2ef842e891a3c8c44efe2938f313d76c64ec | 891646f29b88b8156d7b6e3b8f01dfb186027a60cd932219f94622ca9a35d60c |
| results/lf_votes.csv | 18d20241fcb664d934f886cb0f5c0d83f42a001a5dceb65f6f81fce737a540f8 | 98abd73b1096f6ec203730b060c511c97115e77f09f622fe1e56bc7399b10bd8 |
| Snorkel/weak_labels.csv | 0c2b0c1d987e16e921b845b59691f16262eedcd4a756a7ebe77a8b30218b30de | 4ddb71647b8bdeaf6008caad7b12dc8d76dbe0ab1d193863b091ced5c949eee0 |

</details>
