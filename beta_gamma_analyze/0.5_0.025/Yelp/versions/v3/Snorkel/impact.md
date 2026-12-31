# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 17965 | 2337 |
| LF 覆盖 | 13941 → 21028 | 1783 → 2736 |
| LF 新增 / 丢失覆盖 | 7315 / 228 | 966 / 13 |
| 聚合输出 | 13941 → 21028 | 1783 → 2736 |
| 新增 / 丢失输出 | 7315 / 228 | 966 / 13 |
| 预测变化样本 | 7823 | 1023 |
| 类别翻转 | 280 | 44 |
| 投票未变但聚合预测变化 | 32 | 3 |
| LF 冲突 | 574 → 2503 | 70 → 290 |
| 概率变化样本 | 19021 | 2392 |
| 最大概率差的均值 | 0.115987 | 0.121664 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 61.50% |
| 全量 Macro-F1 | 55.40% | 69.87% |

验证集：修复 775 · 退化 15 · 新增误标 235


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 2038 | 241 |
| lf_neg_mediocrity_phrase | 4623 | 581 |
| lf_pos_short_enthusiasm | 2643 | 373 |
| lf_neg_structural_complaint | 1516 | 195 |
| lf_pos_contrast_lexicon | 12527 | 1645 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 453a2da18a1ae90e0168296916b9f7d82ec699c19da6e397bea2dd3a04704435 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | dd35bb8e49564732becc3c9033f2bf4b9d1b83248e6ba08ca68abc85ad85996e |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | 2901b5bfebd4c664af83d2094c2515e6491aa56bb4ba8d54053a82433ea70067 |

</details>
