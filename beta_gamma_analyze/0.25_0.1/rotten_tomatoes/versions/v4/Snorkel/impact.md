# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1697 | 219 |
| LF 覆盖 | 2794 → 3425 | 338 → 426 |
| LF 新增 / 丢失覆盖 | 631 / 0 | 88 / 0 |
| 聚合输出 | 2794 → 3425 | 338 → 426 |
| 新增 / 丢失输出 | 631 / 0 | 88 / 0 |
| 预测变化样本 | 685 | 98 |
| 类别翻转 | 54 | 10 |
| 投票未变但聚合预测变化 | 12 | 4 |
| LF 冲突 | 99 → 170 | 12 → 20 |
| 概率变化样本 | 3065 | 379 |
| 最大概率差的均值 | 0.049262 | 0.054959 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.82% | 32.02% |
| 全量 Macro-F1 | 38.61% | 44.91% |

验证集：修复 71 · 退化 5 · 新增误标 27


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_residual_lexicon_v2 | 1059 | 134 |
| lf_neg_residual_lexicon_v3 | 364 | 50 |
| lf_pos_endorsement_pattern | 114 | 19 |
| lf_neg_predictable_cliche | 250 | 30 |
| lf_neg_goes_nowhere_pattern | 57 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f9ec6be78d66eb70820401971a85bcba8043c0a05c2522781e29cd5642b31830 | 8031c74fc9395f18cfdbb9cba31990f006d7a14791f26eb684c9448e1e79bb0b |
| results/lf_votes.csv | c94a41255cc4c99295c3473a9574586b42b8f6b08b77abceae04ece65fd96857 | ea5a19e28459387c27446f165f69284ed4648980fb05051501f5859fe29a6585 |
| Snorkel/weak_labels.csv | aaca48712e2076ed16cc568e9f1a1492d845a2422f7e0347f3c113b7bb0cf280 | 84c1ee2a64591f93b7b141a42cf860da6f15d254adda11595e874b6fab21b308 |

</details>
