# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 323 | 49 |
| LF 覆盖 | 586 → 741 | 81 → 108 |
| LF 新增 / 丢失覆盖 | 155 / 0 | 27 / 0 |
| 聚合输出 | 580 → 726 | 81 → 106 |
| 新增 / 丢失输出 | 155 / 9 | 27 / 2 |
| 预测变化样本 | 164 | 29 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 16 | 0 → 2 |
| 概率变化样本 | 165 | 29 |
| 最大概率差的均值 | 0.044844 | 0.055769 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.46% | 36.54% |
| 全量 Macro-F1 | 42.35% | 51.27% |

验证集：修复 23 · 退化 2 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_women_capability_restriction | 68 | 14 |
| lf_new_nonsexist_casual_gender_commentary | 247 | 31 |
| lf_new_sexist_men_role_restriction | 8 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 262f8200faadd4b2f20b5f11dbc03e53dce0c6dd071b10b830f29cda4d844065 | c5b685d3ca872f6665edf311f6d31eb6e295e8ebedafcfa24b972d37f1976e28 |
| results/lf_votes.csv | 25f671b9c7e843739a84b01fe87e3855a4dfa404e3f589ee197cd095340605e7 | 19edded4d3f9c707b340519ae43dcc0dfab2a562a1b497aec0bb1092a93edea7 |
| simple_vote/weak_labels.csv | 8e5343274b7e40e82a9dc0a4f9a4a879ea7f8bb2a6c04af16c79a1c43c3025ef | d28e2b0e02a81998cf4e17bdd29c09ef3788c8d8c1cb2ea0ce384006715b56d8 |

</details>
