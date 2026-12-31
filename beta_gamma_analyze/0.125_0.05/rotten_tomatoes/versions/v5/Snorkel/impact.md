# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 411 | 61 |
| LF 覆盖 | 3185 → 3288 | 393 → 416 |
| LF 新增 / 丢失覆盖 | 103 / 0 | 23 / 0 |
| 聚合输出 | 3185 → 3288 | 393 → 416 |
| 新增 / 丢失输出 | 103 / 0 | 23 / 0 |
| 预测变化样本 | 124 | 23 |
| 类别翻转 | 21 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 109 → 133 | 16 → 16 |
| 概率变化样本 | 2883 | 378 |
| 最大概率差的均值 | 0.016284 | 0.018460 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.58% | 31.27% |
| 全量 Macro-F1 | 42.60% | 44.50% |

验证集：修复 18 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_lexicon_v2 | 234 | 33 |
| lf_pos_lexicon_v2 | 59 | 9 |
| lf_pos_subtle_praise_pattern | 19 | 3 |
| lf_neg_slight_film_adj | 89 | 15 |
| lf_neg_plot_ending_critique | 48 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b12114943bfbd95dae772f5a0a6411439bd77b7800db4ed2fa2b3bb69c04f298 | 2bddada32a20579329bcfeb21bb377df81d4b19a5dd62606a978ef1132f3647d |
| results/lf_votes.csv | 3c7401004e0071d54c9c61571ba10143954455553414a3367179b034ed8840e5 | 353ba19e3b5e0fcaa010681d1e964c6e0b33594531c2433f42c9e288ac80fbd0 |
| Snorkel/weak_labels.csv | 72b1e6f5117f5e0c8a1e3ce0c12e6dd3db191a9d42d9a18355753337d83ed7af | 71f80056c406c5c59e3fa021970d75c63e9e4402a2e8325b76e7d030e7d50bf4 |

</details>
