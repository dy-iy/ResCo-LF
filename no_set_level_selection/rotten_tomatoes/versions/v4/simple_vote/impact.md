# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 555 | 78 |
| LF 覆盖 | 2712 → 2822 | 345 → 366 |
| LF 新增 / 丢失覆盖 | 110 / 0 | 21 / 0 |
| 聚合输出 | 2642 → 2754 | 335 → 357 |
| 新增 / 丢失输出 | 125 / 13 | 24 / 2 |
| 预测变化样本 | 138 | 26 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 129 | 13 → 15 |
| 概率变化样本 | 159 | 26 |
| 最大概率差的均值 | 0.007824 | 0.011268 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.67% | 28.92% |
| 全量 Macro-F1 | 40.35% | 43.08% |

验证集：修复 24 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | d12044900069255c4f016245ed46f9cc3d5c9e199fe02fb97f9433df6ddfdfc2 | 46abbe5e0a72a5c81309c84470a6c34f5632883055010a6e4858a6fc9eba96ab |
| results/lf_votes.csv | 87a713c205f273c7592066c4ff8de7f1f3603ae536eb1062e1afb00ed7393975 | 555365c65359c3184ce11364c9cc8ce94b44770542a30f9e06826e03f829756d |
| simple_vote/weak_labels.csv | 888964d703f71e77ca9ca8b571b0a2241501773333e230ffff3f690414c9b9f1 | 68b390133313b1fbe10b6f100516700c2334e2bfb06a1de0e4200042301b2e14 |

</details>
