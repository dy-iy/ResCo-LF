# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 22736 | 2924 |
| LF 覆盖 | 13941 → 24301 | 1783 → 3105 |
| LF 新增 / 丢失覆盖 | 10360 / 0 | 1322 / 0 |
| 聚合输出 | 13941 → 24301 | 1783 → 3105 |
| 新增 / 丢失输出 | 10360 / 0 | 1322 / 0 |
| 预测变化样本 | 10832 | 1381 |
| 类别翻转 | 472 | 59 |
| 投票未变但聚合预测变化 | 11 | 1 |
| LF 冲突 | 574 → 4351 | 70 → 588 |
| 概率变化样本 | 22907 | 2875 |
| 最大概率差的均值 | 0.154920 | 0.154856 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 69.76% |
| 全量 Macro-F1 | 55.40% | 76.18% |

验证集：修复 1087 · 退化 13 · 新增误标 294


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_endweighted_lex | 5035 | 604 |
| lf_neg_mixed_expectation | 3914 | 521 |
| lf_pos_endweighted_lex | 15478 | 2006 |
| lf_neg_food_service_failure | 5230 | 702 |
| lf_pos_short_superlative | 882 | 129 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 3cf2a62aa82adf98d2cd89f4c751be0b55fe4b43e170cb1316a50127371dec46 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 33d9cc216f18a121be9ca24c6758cdb8e4d5ba5d2b76a5e4bbd7b8e6669e6117 |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | 219ddd9817e57b2025ce96a7f40cb4b9af9f74e7eb3436aca850a090c4715a61 |

</details>
