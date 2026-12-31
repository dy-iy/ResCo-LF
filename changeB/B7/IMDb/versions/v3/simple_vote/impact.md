# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7990 | 974 |
| LF 覆盖 | 10345 → 12444 | 1293 → 1540 |
| LF 新增 / 丢失覆盖 | 2149 / 50 | 250 / 3 |
| 聚合输出 | 10046 → 12065 | 1248 → 1485 |
| 新增 / 丢失输出 | 2257 / 238 | 263 / 26 |
| 预测变化样本 | 2529 | 296 |
| 类别翻转 | 34 | 7 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 711 | 72 → 99 |
| 概率变化样本 | 2757 | 323 |
| 最大概率差的均值 | 0.064194 | 0.060050 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.60% | 52.24% |
| 全量 Macro-F1 | 57.56% | 65.46% |

验证集：修复 229 · 退化 13 · 新增误标 41


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 730 | 83 |
| lf_pos_verdict_phrase | 250 | 27 |
| lf_neg_quality_lex_tail | 4101 | 516 |
| lf_pos_craft_praise_lex | 2589 | 296 |
| lf_neg_expectation_gap | 704 | 99 |
| lf_pos_underdog_rebuttal | 620 | 82 |
| lf_neg_firstperson_dislike | 86 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | abf25dcbdd8d1ae10c7d9621514e1f4bad9055e707374860a80b1ed1c9e3cb94 | adb0ca8527befe2d7b050c8eb2a748e1d4a9f7440fd74f4d192436315008f6c2 |
| results/lf_votes.csv | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 | 76c232f6de7d3286dc699d872388b0a0d9e58f5e2afaa956e70ebdf0386c142a |
| simple_vote/weak_labels.csv | 6f8d7e07d774e61ba2d37b11f028ddc620d2fa837491c5507caf584a06986e9e | 683a7fa4acd503c86e2dc879f12406769daf8a1958761ce14b393cde57527ceb |

</details>
