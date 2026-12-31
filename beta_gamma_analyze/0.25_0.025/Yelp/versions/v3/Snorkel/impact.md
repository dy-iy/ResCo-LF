# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14860 | 1945 |
| LF 覆盖 | 13941 → 18907 | 1783 → 2434 |
| LF 新增 / 丢失覆盖 | 4966 / 0 | 651 / 0 |
| 聚合输出 | 13941 → 18907 | 1783 → 2434 |
| 新增 / 丢失输出 | 4966 / 0 | 651 / 0 |
| 预测变化样本 | 5661 | 739 |
| 类别翻转 | 695 | 88 |
| 投票未变但聚合预测变化 | 72 | 8 |
| LF 冲突 | 574 → 1783 | 70 → 232 |
| 概率变化样本 | 17293 | 2163 |
| 最大概率差的均值 | 0.107935 | 0.109483 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 53.84% |
| 全量 Macro-F1 | 55.40% | 63.63% |

验证集：修复 534 · 退化 65 · 新增误标 205


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_end_lexicon | 10166 | 1358 |
| lf_neg_decline_arc | 2262 | 292 |
| lf_pos_short_superlative | 1242 | 174 |
| lf_neg_lukewarm_price | 1535 | 197 |
| lf_neg_balanced_lexicon | 1797 | 193 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 9594588d05efc79e6ccb90d7c0614b96bf8833229581d7cfac7e9573e320d770 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 6e8abf5882bafc9306d0177eca0eebf6c2b7df04260311e563b427271f891afb |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | 5f2a50d5912e7f1b84551b7ac309839dfd1a3c7d4b7b33befdcaee034e2580f9 |

</details>
