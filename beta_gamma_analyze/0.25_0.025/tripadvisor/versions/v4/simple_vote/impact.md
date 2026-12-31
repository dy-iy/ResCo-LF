# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 9686 | 1443 |
| LF 覆盖 | 10901 → 11775 | 1584 → 1711 |
| LF 新增 / 丢失覆盖 | 874 / 0 | 127 / 0 |
| 聚合输出 | 10179 → 11314 | 1495 → 1656 |
| 新增 / 丢失输出 | 1390 / 255 | 198 / 37 |
| 预测变化样本 | 1672 | 240 |
| 类别翻转 | 27 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1324 → 1620 | 175 → 222 |
| 概率变化样本 | 2086 | 303 |
| 最大概率差的均值 | 0.054070 | 0.055675 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.12% | 85.30% |
| 全量 Macro-F1 | 79.26% | 83.64% |

验证集：修复 179 · 退化 11 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_discourse_balance | 8776 | 1298 |
| lf_neg_discourse_balance | 643 | 102 |
| lf_pos_verdict_phrases | 676 | 103 |
| lf_neg_verdict_phrases | 289 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1b9d6163bf95ee8bf833ce4f56dfa570afe9d9c8cc2e1472170a4b5dc146a847 | 0be4f57088a41e2e84b6ba29240d7c37462b6a360600c601fef2d835c88a4edc |
| results/lf_votes.csv | b4ea33aedefa700fbdd97aa813ab5be348586a376480a748ac6b97279f4c4dce | aa33f89e9c25ed56bef98b6b3b565caa456764a2e6af546066cb006950c2b459 |
| simple_vote/weak_labels.csv | 9bac71d67f61f5cf254d4c648ebe95beeda60397cd9f8b603e1aaa663c954440 | 45d1c779fe62dcc681bd2799f391a4f52fbb3bd259162c371c8f92f7f22861ca |

</details>
