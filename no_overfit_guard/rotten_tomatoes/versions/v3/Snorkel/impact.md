# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 616 | 90 |
| LF 覆盖 | 2845 → 3017 | 328 → 371 |
| LF 新增 / 丢失覆盖 | 207 / 35 | 50 / 7 |
| 聚合输出 | 2845 → 3017 | 328 → 371 |
| 新增 / 丢失输出 | 207 / 35 | 50 / 7 |
| 预测变化样本 | 262 | 60 |
| 类别翻转 | 20 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 81 | 4 → 8 |
| 概率变化样本 | 2615 | 332 |
| 最大概率差的均值 | 0.017614 | 0.029376 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.51% | 28.45% |
| 全量 Macro-F1 | 37.14% | 41.96% |

验证集：修复 46 · 退化 4 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_worth_seeing | 1 | 1 |
| lf_lb_positive_praise_net | 80 | 12 |
| lf_pat_pos_affect_craft | 299 | 44 |
| lf_neg_deficit_explicit | 222 | 32 |
| lf_struct_concessive_negative_tail | 37 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ae95859338e37e02cb1b08828faeb222c762d61697b47ab08710c4928e1a2c09 | 25b96b3ce00c524521e7907d810012ec6fa8a965f0f28373b90ec503e14d9db6 |
| results/lf_votes.csv | 92214d3a273722cd482982049674996101d3a5a5309cb988c8001af0002ac19e | c0786f5712ca61144c69dd514da72d5a2289e3488f18edff8b05a122b14442dc |
| Snorkel/weak_labels.csv | fc27e9274b46eee84a6901a3d13940f4aa281c6dc3c450f06b694718caf1260c | 16c4786d07999fd71197ede402f856c81f94c4843cc3c32708a9ad2e98351281 |

</details>
