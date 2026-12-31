# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7078 | 1040 |
| LF 覆盖 | 5290 → 8812 | 753 → 1301 |
| LF 新增 / 丢失覆盖 | 3563 / 41 | 553 / 5 |
| 聚合输出 | 5290 → 8812 | 753 → 1301 |
| 新增 / 丢失输出 | 3563 / 41 | 553 / 5 |
| 预测变化样本 | 3935 | 609 |
| 类别翻转 | 331 | 51 |
| 投票未变但聚合预测变化 | 229 | 33 |
| LF 冲突 | 134 → 262 | 13 → 32 |
| 概率变化样本 | 7313 | 1086 |
| 最大概率差的均值 | 0.071619 | 0.077866 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.54% | 67.70% |
| 全量 Macro-F1 | 43.46% | 67.81% |

验证集：修复 565 · 退化 13 · 新增误标 39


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
| Snorkel/metrics.json | 4041742eec5269a57517113fa0da5097d87c7de4bfd44f7560e4cef717a4029f | 69a10f11b54eec3025e990cf902d2ef842e891a3c8c44efe2938f313d76c64ec |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 18d20241fcb664d934f886cb0f5c0d83f42a001a5dceb65f6f81fce737a540f8 |
| Snorkel/weak_labels.csv | 7e35546d1ed6ff16698ebd8b06071482c0bde8a01f7184ab264eb70eb7b75ca5 | 0c2b0c1d987e16e921b845b59691f16262eedcd4a756a7ebe77a8b30218b30de |

</details>
