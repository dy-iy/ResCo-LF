# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4095 | 509 |
| LF 覆盖 | 21028 → 21488 | 2736 → 2770 |
| LF 新增 / 丢失覆盖 | 656 / 196 | 68 / 34 |
| 聚合输出 | 21028 → 21488 | 2736 → 2770 |
| 新增 / 丢失输出 | 656 / 196 | 68 / 34 |
| 预测变化样本 | 1337 | 159 |
| 类别翻转 | 485 | 57 |
| 投票未变但聚合预测变化 | 99 | 10 |
| LF 冲突 | 2503 → 2286 | 290 → 266 |
| 概率变化样本 | 15861 | 1995 |
| 最大概率差的均值 | 0.037695 | 0.036450 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.50% | 63.95% |
| 全量 Macro-F1 | 69.87% | 72.94% |

验证集：修复 111 · 退化 18 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_contrast_lexicon | 766 | 102 |
| lf_neg_numeric_grievance_struct | 1524 | 190 |
| lf_neg_service_narrative_lex | 1257 | 165 |
| lf_neg_tail_verdict_lex | 1575 | 201 |
| lf_neg_price_value_lex | 590 | 74 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 453a2da18a1ae90e0168296916b9f7d82ec699c19da6e397bea2dd3a04704435 | 27e7482a9be73eebb984a443fc6aa5d93700017e9773cc96ce77f719304c8942 |
| results/lf_votes.csv | dd35bb8e49564732becc3c9033f2bf4b9d1b83248e6ba08ca68abc85ad85996e | 79519f3350811720bec1352426e37451708c4694590d1fa3942e9918b1ce3705 |
| Snorkel/weak_labels.csv | 2901b5bfebd4c664af83d2094c2515e6491aa56bb4ba8d54053a82433ea70067 | 6cb6c4e5a39dd1c9260e3a94b577b6b08f76f9e2cec6b81817d4fdd2564db523 |

</details>
