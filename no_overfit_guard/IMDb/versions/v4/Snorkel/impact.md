# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5356 | 637 |
| LF 覆盖 | 13543 → 13137 | 1670 → 1634 |
| LF 新增 / 丢失覆盖 | 489 / 895 | 64 / 100 |
| 聚合输出 | 13543 → 13137 | 1670 → 1634 |
| 新增 / 丢失输出 | 489 / 895 | 64 / 100 |
| 预测变化样本 | 1667 | 191 |
| 类别翻转 | 283 | 27 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 727 → 848 | 101 → 115 |
| 概率变化样本 | 8343 | 1062 |
| 最大概率差的均值 | 0.048512 | 0.043613 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.20% | 56.60% |
| 全量 Macro-F1 | 64.44% | 67.53% |

验证集：修复 80 · 退化 45 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_pos_net_long | 1560 | 197 |
| lf_pos_tail_turnaround_net | 2214 | 250 |
| lf_neg_concession_tail_turn | 982 | 116 |
| lf_neg_craft_execution_lex | 791 | 97 |
| lf_neg_disappoint_fail_long | 713 | 77 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d73ec7a9c9f913753c0000593ba55ef34966317cbc5c1bbd449b641b157d6653 | 9a84b21eec9ac7ed1f773cf7c6f82cf636318ae047cfdff296fa271937c3cf6f |
| results/lf_votes.csv | 10058d7c8bc58d49d3ec0b4a22fe0db3cbbe3f4077cec996cac87376bc38c5fa | 1b99508a589fac676d6234a37dc5058081d183757eca92d2d0d929a8a722f6d0 |
| Snorkel/weak_labels.csv | d4d71c1a21f92dad94977776e69cc63c5df63e3c9c4c928dbf8c84a5cd0b1f00 | f09fe7d7fa114719636ef85429d20e3ea726c7edcaec4f0d87f5c7bc3412a930 |

</details>
