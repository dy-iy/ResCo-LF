# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 711 | 116 |
| LF 覆盖 | 2661 → 2712 | 325 → 345 |
| LF 新增 / 丢失覆盖 | 141 / 90 | 35 / 15 |
| 聚合输出 | 2661 → 2712 | 325 → 345 |
| 新增 / 丢失输出 | 141 / 90 | 35 / 15 |
| 预测变化样本 | 386 | 73 |
| 类别翻转 | 155 | 23 |
| 投票未变但聚合预测变化 | 103 | 15 |
| LF 冲突 | 151 → 110 | 15 → 13 |
| 概率变化样本 | 2571 | 332 |
| 最大概率差的均值 | 0.035093 | 0.046054 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.66% | 27.32% |
| 全量 Macro-F1 | 35.75% | 41.02% |

验证集：修复 50 · 退化 11 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_praise | 212 | 28 |
| lf_pos_lexicon_endorsement | 355 | 55 |
| lf_pos_quality_affirmation | 58 | 17 |
| lf_neg_lexicon_weighted | 73 | 14 |
| lf_neg_end_verdict | 67 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5583dd240f4cc7f4253f76bfbca385e5468f469016ddc159b26cdd9f22f02807 | 3ef3d6b4864e6cee1e19a0e4d13dbbcafe4dbb56c862b10a1813248b49a86d7d |
| results/lf_votes.csv | eb2f8e39d4e001bfe7f47a8bf038c090cd45d40b76f57996dfcdff03353d4c28 | 87a713c205f273c7592066c4ff8de7f1f3603ae536eb1062e1afb00ed7393975 |
| Snorkel/weak_labels.csv | a6720d807d9cef97abb40870186adb448abb37429f8c352c15dbb3da97e0cb85 | 46144b70394e9e565e54067d480e2b7c8ce365a1ba277ace4cdc4a07e42ec4df |

</details>
