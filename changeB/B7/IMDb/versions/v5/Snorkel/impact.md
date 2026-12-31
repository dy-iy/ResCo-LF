# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4089 | 516 |
| LF 覆盖 | 12686 → 13300 | 1581 → 1665 |
| LF 新增 / 丢失覆盖 | 665 / 51 | 87 / 3 |
| 聚合输出 | 12686 → 13300 | 1581 → 1665 |
| 新增 / 丢失输出 | 665 / 51 | 87 / 3 |
| 预测变化样本 | 792 | 102 |
| 类别翻转 | 76 | 12 |
| 投票未变但聚合预测变化 | 16 | 2 |
| LF 冲突 | 767 → 1042 | 102 → 129 |
| 概率变化样本 | 8725 | 1078 |
| 最大概率差的均值 | 0.023935 | 0.025001 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.24% | 58.88% |
| 全量 Macro-F1 | 68.89% | 70.68% |

验证集：修复 71 · 退化 5 · 新增误标 28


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
| Snorkel/metrics.json | 0ed63f2545ff0445548a2ce5dbf8a7d0f91c3a7b1b8f4139ad9c4eeb3d3de399 | 0aa3410cddf1103ecba979b7109b542d22aeb1ee2793082d094e43995f779e65 |
| results/lf_votes.csv | b57e02cbf3e920ef53187421da2517bb070740996bc5dede422e46a7407198ec | efbbd3383bb7b01283ec261a03b4e42eda5f631b9f5f18392b6e5dbfe85f2301 |
| Snorkel/weak_labels.csv | 99f855bf4d3c2c598da1e0158614d4146459a84617b6344ffcfd937b430f5886 | 8c8beb07189a46885eefd8a979542d63f9aba1100fa401ff1c4daaf6a258a11f |

</details>
