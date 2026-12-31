# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 278 | 41 |
| LF 覆盖 | 2890 → 2845 | 355 → 339 |
| LF 新增 / 丢失覆盖 | 41 / 86 | 2 / 18 |
| 聚合输出 | 2890 → 2845 | 355 → 339 |
| 新增 / 丢失输出 | 41 / 86 | 2 / 18 |
| 预测变化样本 | 131 | 20 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 89 → 81 | 13 → 12 |
| 概率变化样本 | 2160 | 272 |
| 最大概率差的均值 | 0.006562 | 0.007610 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.61% | 26.95% |
| 全量 Macro-F1 | 40.93% | 40.50% |

验证集：修复 1 · 退化 8 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 18 | 5 |
| lf_negative_falls_short | 1 | 1 |
| lf_pos_lexicon_balance | 134 | 25 |
| lf_pos_endorsement_pattern | 134 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f8a00b3158da489e7d2865d6939550908d64a5b3bb2496ad95e2ed24beedcccd | e4976a1e0c5da5ffbf3a95d89893fc0725d82ec8fd3ff85b97262afd34c483f9 |
| results/lf_votes.csv | 22063000ba34f0d0a54739d86c663c4c5c068d0f7ea8180d9fa7ead60efd7606 | dc98b3a11209172bd9d2f3f5dfff7a5420d2f353a2ce7f410d2845d37fcbd9a3 |
| Snorkel/weak_labels.csv | 6c514e23cd881b5d2f302e5a3b05c70a46779b37f6f559d20ea9ee52622f6cef | 7ba2ae953be03321036fca580d244cd63400fd019f7a6d5630e2ee37b5ca301c |

</details>
