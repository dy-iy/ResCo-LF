# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 608 | 77 |
| LF 覆盖 | 3104 → 3208 | 381 → 405 |
| LF 新增 / 丢失覆盖 | 118 / 14 | 26 / 2 |
| 聚合输出 | 3035 → 3126 | 371 → 395 |
| 新增 / 丢失输出 | 129 / 38 | 28 / 4 |
| 预测变化样本 | 168 | 32 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 118 | 13 → 13 |
| 概率变化样本 | 178 | 32 |
| 最大概率差的均值 | 0.009594 | 0.014335 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.67% | 32.02% |
| 全量 Macro-F1 | 43.10% | 45.77% |

验证集：修复 26 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_pos_warmth_style_balance | 236 | 42 |
| lf_neg_harsh_dismissal_pattern | 90 | 10 |
| lf_neg_explicit_bad_quality | 21 | 5 |
| lf_neg_craft_lex_balance | 51 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c082c93f18534cb53495b688bcf1cfc7db9a270d146b747916d0d31fe6b6c7af | e5acba62860fd47743ffaff3bd2b99d99f49c0c97200e45fe55dfe56a00ac9d0 |
| results/lf_votes.csv | 32a18336a8d7b2773d0374b60c0c87f2e734e3af7a3dff1e35ce2e71597c80b6 | c19026f27bd6df887a41612814af35fd6d406b2a2a941079770aceccfcf89334 |
| simple_vote/weak_labels.csv | eef9d33050f414fedc1fce9292a3ac30d2ebb8dffef0a3641cb526a71f335f1c | 9c88d77dfee9560fc2e4706d5b823eeb5865dc5b2b60d2a5f57d06d81970505b |

</details>
