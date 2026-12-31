# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 516 | 81 |
| LF 覆盖 | 2970 → 3125 | 364 → 389 |
| LF 新增 / 丢失覆盖 | 159 / 4 | 29 / 4 |
| 聚合输出 | 2914 → 3065 | 353 → 380 |
| 新增 / 丢失输出 | 173 / 22 | 33 / 6 |
| 预测变化样本 | 195 | 39 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 74 → 101 | 14 → 16 |
| 概率变化样本 | 207 | 40 |
| 最大概率差的均值 | 0.011264 | 0.017762 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.89% | 30.23% |
| 全量 Macro-F1 | 41.31% | 43.94% |

验证集：修复 27 · 退化 2 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_balance_twist | 10 | 4 |
| lf_pos_praise_pattern_v2 | 1 | 4 |
| lf_pos_tempered_praise | 23 | 8 |
| lf_pos_phrase_lexicon | 376 | 45 |
| lf_neg_overlong_static | 47 | 11 |
| lf_neg_diminish_phrase_lex | 79 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 95a937a447f71cb434fa4d827979ced97fcc7b83eee26d87003f5712fe6c1931 | 39af859a33f9f0e2d5264fae7ca5a8bb7df5d20261bb7264ca9de7aad0cc56ae |
| results/lf_votes.csv | 78ad407f60764b8a3e6fca09b0e33babadaff50ba449fbe57cc5a706369f164f | 4187ed6de437f11dbe1970dd992b7329a8bbb7196b2503e66b4f78f5fb9f57b7 |
| simple_vote/weak_labels.csv | 604a10f1b27ed84bd0c04eb32b7b8091b455a8b1046bb7d9e982f0e531ecbb32 | 0ced51d3a251efdc66c0b81ca59ef1c122ce0264db00b42eac961aae1586c62b |

</details>
