# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 855 | 115 |
| LF 覆盖 | 3425 → 3637 | 426 → 463 |
| LF 新增 / 丢失覆盖 | 238 / 26 | 43 / 6 |
| 聚合输出 | 3425 → 3637 | 426 → 463 |
| 新增 / 丢失输出 | 238 / 26 | 43 / 6 |
| 预测变化样本 | 291 | 56 |
| 类别翻转 | 27 | 7 |
| 投票未变但聚合预测变化 | 2 | 2 |
| LF 冲突 | 170 → 201 | 20 → 25 |
| 概率变化样本 | 3059 | 403 |
| 最大概率差的均值 | 0.022304 | 0.028995 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.02% | 35.21% |
| 全量 Macro-F1 | 44.91% | 48.23% |

验证集：修复 41 · 退化 7 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 57 | 12 |
| lf_pos_effectiveness_lexicon | 451 | 57 |
| lf_pos_form_elegance | 74 | 17 |
| lf_neg_craft_lexicon_v4 | 243 | 32 |
| lf_neg_insufficient_pattern | 66 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8031c74fc9395f18cfdbb9cba31990f006d7a14791f26eb684c9448e1e79bb0b | 3dc47a07f472236911735654dced6d741998ca46217f3cb3b33ab77094057e26 |
| results/lf_votes.csv | ea5a19e28459387c27446f165f69284ed4648980fb05051501f5859fe29a6585 | 7d22f1fc6befb1614f185b9d43d85417a7d13dbdc76890d39135b1d9f2cbfd3a |
| Snorkel/weak_labels.csv | 84c1ee2a64591f93b7b141a42cf860da6f15d254adda11595e874b6fab21b308 | dbe3c8df80bcd2dc28288f87d96dda915fdb957684d84f3f8a6b27f7b8278f62 |

</details>
