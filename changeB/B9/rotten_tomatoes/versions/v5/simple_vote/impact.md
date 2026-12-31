# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 944 | 125 |
| LF 覆盖 | 3125 → 3441 | 389 → 424 |
| LF 新增 / 丢失覆盖 | 323 / 7 | 37 / 2 |
| 聚合输出 | 3065 → 3370 | 380 → 408 |
| 新增 / 丢失输出 | 336 / 31 | 37 / 9 |
| 预测变化样本 | 370 | 46 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 101 → 132 | 16 → 21 |
| 概率变化样本 | 396 | 49 |
| 最大概率差的均值 | 0.022003 | 0.021721 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.23% | 32.86% |
| 全量 Macro-F1 | 43.94% | 46.60% |

验证集：修复 31 · 退化 3 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_phrase_lexicon | 41 | 8 |
| lf_neg_diminish_phrase_lex | 6 | 3 |
| lf_pos_appreciation_tail_lexicon | 653 | 82 |
| lf_neg_tail_net_lexicon | 97 | 9 |
| lf_neg_craft_complaint_pattern | 20 | 5 |
| lf_pos_strong_recommend_pattern | 124 | 20 |
| lf_neg_strong_critique_phrases | 88 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39af859a33f9f0e2d5264fae7ca5a8bb7df5d20261bb7264ca9de7aad0cc56ae | 2ebf717e1c51f545a34473a7db9a9a64b2fb92e3aebfbc47ca74b3816f009bea |
| results/lf_votes.csv | 4187ed6de437f11dbe1970dd992b7329a8bbb7196b2503e66b4f78f5fb9f57b7 | 874f5dba0f71e6377bd0c12cf501966a9ab79d552f4662035ae9d8ff2fbfeb2a |
| simple_vote/weak_labels.csv | 0ced51d3a251efdc66c0b81ca59ef1c122ce0264db00b42eac961aae1586c62b | e1c56aa288c23c5cfdaef735dbc606e9a826aa345d84c94f7d8b99f5cb1e482f |

</details>
