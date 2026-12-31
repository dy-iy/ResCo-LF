# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 544 | 106 |
| LF 覆盖 | 11168 → 11163 | 1616 → 1615 |
| LF 新增 / 丢失覆盖 | 3 / 8 | 3 / 4 |
| 聚合输出 | 10632 → 10657 | 1530 → 1544 |
| 新增 / 丢失输出 | 54 / 29 | 20 / 6 |
| 预测变化样本 | 83 | 26 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 892 → 868 | 135 → 129 |
| 概率变化样本 | 120 | 30 |
| 最大概率差的均值 | 0.003059 | 0.005168 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.52% | 79.13% |
| 全量 Macro-F1 | 80.62% | 81.21% |

验证集：修复 15 · 退化 4 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_expectation_gap_pattern | 351 | 72 |
| lf_neg_value_letdown_pattern | 474 | 91 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1c7cdde0601e613f81427260872f9cca0ffc8d4a5932780163986197b35c16b9 | eafd4b76723b2a65a2a238dc0a00fb6f5bb9956ff966eead3baa0022f2350e5f |
| results/lf_votes.csv | 2852919a6e5ce147355b7fee069215f8a7e1b6b97565dd41339227bf4cef236e | d62810ebe0acc00f6869f391e8666468d1f5f26a856e5a12632c7fa5b8b6f3aa |
| simple_vote/weak_labels.csv | 947d29dd262a6704cc4a44b55d118c709e7b75f6831c8ceba35c1d4bbd7e1b5e | 6b7101e886b7110295cd4fd3aa52e9ac0c8fe741b6aedb9ee764ee0357a3fb69 |

</details>
