# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1869 | 227 |
| LF 覆盖 | 3017 → 3638 | 371 → 458 |
| LF 新增 / 丢失覆盖 | 650 / 29 | 95 / 8 |
| 聚合输出 | 3017 → 3638 | 371 → 458 |
| 新增 / 丢失输出 | 650 / 29 | 95 / 8 |
| 预测变化样本 | 726 | 109 |
| 类别翻转 | 47 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 81 → 184 | 8 → 22 |
| 概率变化样本 | 3213 | 419 |
| 最大概率差的均值 | 0.046230 | 0.053211 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.45% | 34.84% |
| 全量 Macro-F1 | 41.96% | 48.44% |

验证集：修复 74 · 退化 6 · 新增误标 27


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lb_negative_pan_net | 142 | 24 |
| lf_lb_pos_agreeable_net | 968 | 108 |
| lf_lb_neg_craft_deficit | 675 | 83 |
| lf_pat_neg_no_endorsement | 100 | 13 |
| lf_pat_pos_mild_endorsement | 119 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 25b96b3ce00c524521e7907d810012ec6fa8a965f0f28373b90ec503e14d9db6 | 17318914277a2d022291ab20cef1cd53dbdbeb638bee5d77fa905e273ded4d7c |
| results/lf_votes.csv | c0786f5712ca61144c69dd514da72d5a2289e3488f18edff8b05a122b14442dc | 62595066ce08c515f1b8578b1b2a7c30b2f720d7cefdd1e2bdf537b6507345aa |
| Snorkel/weak_labels.csv | 16c4786d07999fd71197ede402f856c81f94c4843cc3c32708a9ad2e98351281 | 636a52b02746a5de7bb31f255e93019b83e00c6de854f082fb2257d91e1b8bd5 |

</details>
