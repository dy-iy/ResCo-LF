# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4089 | 516 |
| LF 覆盖 | 12686 → 13300 | 1581 → 1665 |
| LF 新增 / 丢失覆盖 | 665 / 51 | 87 / 3 |
| 聚合输出 | 12364 → 12863 | 1546 → 1622 |
| 新增 / 丢失输出 | 750 / 251 | 99 / 23 |
| 预测变化样本 | 1008 | 125 |
| 类别翻转 | 7 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 767 → 1042 | 102 → 129 |
| 概率变化样本 | 1305 | 159 |
| 最大概率差的均值 | 0.026175 | 0.025623 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.32% | 57.84% |
| 全量 Macro-F1 | 68.32% | 70.14% |

验证集：修复 76 · 退化 13 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_contrast_conclusion | 726 | 110 |
| lf_pos_underdog_rebuttal | 90 | 12 |
| lf_neg_faint_praise_lex | 777 | 104 |
| lf_neg_disengagement_lex | 412 | 68 |
| lf_pos_nostalgia_rewatch | 1214 | 135 |
| lf_neg_wanted_to_like | 91 | 11 |
| lf_pos_fan_conditional | 1387 | 155 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4e197002d0f0f33a208b3e80d5e5e222f1711edfdd97ec0071446a54af8e522d | 4b88d97b31b553f8168523a8ead5e7c12bd48185ce7123652e872d0dde9b6289 |
| results/lf_votes.csv | b57e02cbf3e920ef53187421da2517bb070740996bc5dede422e46a7407198ec | efbbd3383bb7b01283ec261a03b4e42eda5f631b9f5f18392b6e5dbfe85f2301 |
| simple_vote/weak_labels.csv | 71bffb99ee19fa463523f86dd970732844842b463e386097b12ab6ae82f8620c | 468962ac79e09a2e975ad7fa538b41b1f01921237cd5e62a054e130f23613ba7 |

</details>
