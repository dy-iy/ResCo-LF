# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 610 | 96 |
| LF 覆盖 | 7747 → 7946 | 956 → 992 |
| LF 新增 / 丢失覆盖 | 204 / 5 | 37 / 1 |
| 聚合输出 | 7747 → 7946 | 956 → 992 |
| 新增 / 丢失输出 | 204 / 5 | 37 / 1 |
| 预测变化样本 | 211 | 39 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 75 → 104 | 9 → 13 |
| 概率变化样本 | 6932 | 863 |
| 最大概率差的均值 | 0.001453 | 0.003121 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.68% | 66.99% |
| 全量 Macro-F1 | 52.51% | 53.14% |

验证集：修复 35 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 24 | 8 |
| lf_lex_scam_promise_vs_concrete | 39 | 11 |
| lf_struct_concrete_duties_nonscam | 548 | 78 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f4382f78773cc5cb16fa87b011bfe5c00248293dcea9d92166514cdc9b1fe229 | 9926b378dc4c11faee7d4cf1c8a7a44162fea2b29bbaf6edc157e32dca9f8c1b |
| results/lf_votes.csv | 699df4419e3619362c862489412ca44ab5469cbc8b630435813e1410a393efe3 | 29664d63eae70282d058ef75744a72a0f8f8a729f4dfe45742a0da919b14b06b |
| Snorkel/weak_labels.csv | 3a2494c10c9235509d031f9526a2b165ab0962bd1316cd99d6de9909c29f7eaa | 9c4b01ad1c9bb5127399711660480458c53b3297f017f4e133fb658e937ea140 |

</details>
