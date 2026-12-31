# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7078 | 1040 |
| LF 覆盖 | 5290 → 8812 | 753 → 1301 |
| LF 新增 / 丢失覆盖 | 3563 / 41 | 553 / 5 |
| 聚合输出 | 5176 → 8632 | 742 → 1279 |
| 新增 / 丢失输出 | 3611 / 155 | 553 / 16 |
| 预测变化样本 | 3774 | 574 |
| 类别翻转 | 8 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 262 | 13 → 32 |
| 概率变化样本 | 3808 | 576 |
| 最大概率差的均值 | 0.147149 | 0.157514 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.47% | 67.05% |
| 全量 Macro-F1 | 50.67% | 68.13% |

验证集：修复 529 · 退化 6 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 209 | 24 |
| lf_pos_quality_lexicon_balance | 6271 | 928 |
| lf_neg_tail_conclusion_lex | 174 | 34 |
| lf_neg_strong_rejection_pattern | 259 | 32 |
| lf_pos_value_clean_pattern | 1180 | 176 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 73c696266386d4129dbbd66dcdcbd50bd626f3f3deb2bdb8cb3f44b4fb9b4e75 | 67e1b0b0561d6b3b9032d6a2001753956a14ba4b63fa0c56dbeb7a3ad17c5fbd |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 18d20241fcb664d934f886cb0f5c0d83f42a001a5dceb65f6f81fce737a540f8 |
| simple_vote/weak_labels.csv | 79da520d3400dffdf337abc79d5f9275f24b2815521116bbfbcad8900ed8d306 | 386ec088fed8740e4f1d8c923c787778b1bbf938e670c5353a4faa055ce266b8 |

</details>
