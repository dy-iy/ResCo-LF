# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 11435 | 1425 |
| LF 覆盖 | 11331 → 13960 | 1420 → 1748 |
| LF 新增 / 丢失覆盖 | 2716 / 87 | 340 / 12 |
| 聚合输出 | 10950 → 13537 | 1360 → 1689 |
| 新增 / 丢失输出 | 2895 / 308 | 373 / 44 |
| 预测变化样本 | 3243 | 421 |
| 类别翻转 | 40 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 647 → 1040 | 99 → 140 |
| 概率变化样本 | 3587 | 461 |
| 最大概率差的均值 | 0.081055 | 0.081748 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.08% | 59.80% |
| 全量 Macro-F1 | 63.42% | 71.30% |

验证集：修复 293 · 退化 25 · 新增误标 84


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 750 | 78 |
| lf_neg_mixed_tail_net | 3587 | 487 |
| lf_pos_praise_tail_net | 6599 | 780 |
| lf_neg_plot_script_fail | 2033 | 251 |
| lf_neg_contrast_disappoint_net | 1284 | 190 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 24c11ed0854660f31c771b2a8c8e9bd22ba9d48f995559ec5fa91502ee6e7a1b | 3f84b8475e0429d7aa24164b484d6d3f95a1509c79084f9b23519d1c084cd5c3 |
| results/lf_votes.csv | d351bc2f8e3799afb818fb77387de98a2a0af6f5d6e2d579d7bb42a905169a12 | 76561b2a00c32c89a673d9cef8bc759b994f80258280d90d0397557aa8a8b93b |
| simple_vote/weak_labels.csv | 4fce06a6e3b2d820a3aad1f358cd95466b210e0111d9a3cc1b6601bd73d86a68 | 18d8ccaf733f5857148a72b30f324afed878077202bdb7ff26929fa4e850dc0b |

</details>
