# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1038 | 139 |
| LF 覆盖 | 10901 → 10853 | 1607 → 1602 |
| LF 新增 / 丢失覆盖 | 71 / 119 | 8 / 13 |
| 聚合输出 | 10326 → 10390 | 1527 → 1544 |
| 新增 / 丢失输出 | 288 / 224 | 42 / 25 |
| 预测变化样本 | 525 | 71 |
| 类别翻转 | 13 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 972 → 734 | 122 → 89 |
| 概率变化样本 | 646 | 84 |
| 最大概率差的均值 | 0.020743 | 0.019578 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.74% | 79.89% |
| 全量 Macro-F1 | 81.51% | 82.68% |

验证集：修复 35 · 退化 14 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance_net | 179 | 28 |
| lf_neg_expectation_failure_lex | 645 | 80 |
| lf_neg_sleep_discomfort_lex | 144 | 17 |
| lf_neg_food_dining_lex | 66 | 11 |
| lf_neg_star_mismatch | 90 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 93910b0bac9aaaa789095e0b1f0aebfa91765dfd044cf95c91126a0b6044741d | eba2e9db727015133388f3d39a6ed8233792ba7bb9650db9d63bf7198167f8a9 |
| results/lf_votes.csv | 2c28316f75b21e17940ca24d468b752ed32dd4c6053996a904d82bcd67f9140d | 286d6e4bb2cbde3b0f32f3fad5480cd8f51a2dfb01f25d3bb67d0e8380882eab |
| simple_vote/weak_labels.csv | dfc41b8a696a7f8ad679dce2a52685b24c8f2f15daa736a0b3865cddf7e9ffee | 361c70a0942e1e76c2b8d6a969bd25b3c253e5fee75d16ec3a34cd32bdc3bd8d |

</details>
