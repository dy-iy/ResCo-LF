# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 227 | 68 |
| LF 覆盖 | 414 → 497 | 135 → 157 |
| LF 新增 / 丢失覆盖 | 83 / 0 | 22 / 0 |
| 聚合输出 | 414 → 493 | 134 → 154 |
| 新增 / 丢失输出 | 83 / 4 | 22 / 2 |
| 预测变化样本 | 87 | 24 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 5 | 1 → 3 |
| 概率变化样本 | 88 | 24 |
| 最大概率差的均值 | 0.034674 | 0.038961 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.88% | 49.03% |
| 全量 Macro-F1 | 58.96% | 65.20% |

验证集：修复 22 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_profit_testimonial_lexicon | 227 | 68 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d5dcf856fe422b836bd51116fc89281feb086038f871edd5af5c32fea66acaca | fa4cdc8598525c9c653c2b4677da0a5bc4a3b99e806961a961a563f371411ccc |
| results/lf_votes.csv | 494064c23033d1a80127e98dbc6258be299f0cda6e8121bb8c7486730899da2f | 3db19193a07e753a1cd6d1df5f9564f6efa52d94c7ebc643b01353239f201016 |
| simple_vote/weak_labels.csv | ccf63825ffb1eeefd385a46da0b8c923fefea0abd22278d676ea1860a33dfd0e | e40048d99eb4cada7ade0d80a136254caa1af361193f8d823faad09e4d6f028f |

</details>
