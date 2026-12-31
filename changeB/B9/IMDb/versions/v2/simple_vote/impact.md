# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9808 | 1234 |
| LF 覆盖 | 2815 → 10345 | 337 → 1293 |
| LF 新增 / 丢失覆盖 | 7530 / 0 | 956 / 0 |
| 聚合输出 | 2771 → 10046 | 324 → 1248 |
| 新增 / 丢失输出 | 7374 / 99 | 938 / 14 |
| 预测变化样本 | 7479 | 952 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 487 | 13 → 72 |
| 概率变化样本 | 7593 | 966 |
| 最大概率差的均值 | 0.187667 | 0.190573 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 43.60% |
| 全量 Macro-F1 | 20.68% | 57.56% |

验证集：修复 804 · 退化 6 · 新增误标 134


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 334 | 42 |
| lf_pos_net_tail | 5656 | 715 |
| lf_neg_net_tail | 1964 | 258 |
| lf_neg_verdict_phrase | 1530 | 195 |
| lf_neg_contrast_conclusion | 934 | 139 |
| lf_pos_verdict_phrase | 2523 | 268 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | abf25dcbdd8d1ae10c7d9621514e1f4bad9055e707374860a80b1ed1c9e3cb94 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | 6f8d7e07d774e61ba2d37b11f028ddc620d2fa837491c5507caf584a06986e9e |

</details>
