# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 555 | 78 |
| LF 覆盖 | 2712 → 2822 | 345 → 366 |
| LF 新增 / 丢失覆盖 | 110 / 0 | 21 / 0 |
| 聚合输出 | 2712 → 2822 | 345 → 366 |
| 新增 / 丢失输出 | 110 / 0 | 21 / 0 |
| 预测变化样本 | 132 | 24 |
| 类别翻转 | 22 | 3 |
| 投票未变但聚合预测变化 | 10 | 3 |
| LF 冲突 | 110 → 129 | 13 → 15 |
| 概率变化样本 | 2214 | 290 |
| 最大概率差的均值 | 0.012474 | 0.015826 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.32% | 28.92% |
| 全量 Macro-F1 | 41.02% | 42.75% |

验证集：修复 20 · 退化 3 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_affect_lexicon | 323 | 39 |
| lf_neg_dismissive_structure | 87 | 15 |
| lf_pos_lingering_endorsement | 76 | 14 |
| lf_neg_derivative_lexicon | 71 | 11 |
| lf_neg_concession_collapse | 13 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3ef3d6b4864e6cee1e19a0e4d13dbbcafe4dbb56c862b10a1813248b49a86d7d | 4609054bc80f1b6bed352830aad45cff38460673dcb90b34c83cfcba3f4b9845 |
| results/lf_votes.csv | 87a713c205f273c7592066c4ff8de7f1f3603ae536eb1062e1afb00ed7393975 | 555365c65359c3184ce11364c9cc8ce94b44770542a30f9e06826e03f829756d |
| Snorkel/weak_labels.csv | 46144b70394e9e565e54067d480e2b7c8ce365a1ba277ace4cdc4a07e42ec4df | ddf64dfc94e6e323325c3da6b777646638609b66d4e186cb85f6aab256c31f69 |

</details>
