# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7309 | 894 |
| LF 覆盖 | 13941 → 15726 | 1783 → 2031 |
| LF 新增 / 丢失覆盖 | 2703 / 918 | 346 / 98 |
| 聚合输出 | 13941 → 15726 | 1783 → 2031 |
| 新增 / 丢失输出 | 2703 / 918 | 346 / 98 |
| 预测变化样本 | 4113 | 504 |
| 类别翻转 | 492 | 60 |
| 投票未变但聚合预测变化 | 62 | 9 |
| LF 冲突 | 574 → 690 | 70 → 73 |
| 概率变化样本 | 15259 | 1911 |
| 最大概率差的均值 | 0.075245 | 0.073104 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 49.37% |
| 全量 Macro-F1 | 55.40% | 64.03% |

验证集：修复 366 · 退化 67 · 新增误标 40


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1830 | 230 |
| lf_pos_short_superlative | 1459 | 194 |
| lf_neg_staff_friction_balance | 2389 | 291 |
| lf_neg_ok_but_balance | 1806 | 208 |
| lf_neg_contrast_tail_balance | 1382 | 160 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | bd9ec194bf7c5c0d684c91f0b0cd40748f0b19f71537e0814492d1aa4e373b4b |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 0e9d60a550156b06dafae221721dfe796ae331ceaec091d589a59587abc99e3a |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | db185d937e84c6452bcc894938601c583c9487da5684319da12a8fc9374e391b |

</details>
