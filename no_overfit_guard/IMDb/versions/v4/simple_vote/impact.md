# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5356 | 637 |
| LF 覆盖 | 13543 → 13137 | 1670 → 1634 |
| LF 新增 / 丢失覆盖 | 489 / 895 | 64 / 100 |
| 聚合输出 | 13190 → 12764 | 1626 → 1588 |
| 新增 / 丢失输出 | 695 / 1121 | 87 / 125 |
| 预测变化样本 | 1935 | 226 |
| 类别翻转 | 119 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 727 → 848 | 101 → 115 |
| 概率变化样本 | 2221 | 264 |
| 最大概率差的均值 | 0.051507 | 0.047432 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.68% | 55.76% |
| 全量 Macro-F1 | 64.46% | 67.37% |

验证集：修复 88 · 退化 61 · 新增误标 13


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
| simple_vote/metrics.json | 81449d78bc3b79be09386f29a41bfa53762467cbe75d4dee38da5bf066f45d52 | b8f233caa00003140fa9cbd782a78c40ca79b70573cba26db525982f970508b5 |
| results/lf_votes.csv | 10058d7c8bc58d49d3ec0b4a22fe0db3cbbe3f4077cec996cac87376bc38c5fa | 1b99508a589fac676d6234a37dc5058081d183757eca92d2d0d929a8a722f6d0 |
| simple_vote/weak_labels.csv | d3c34064f616c71bcd86cc6195dbd14d131b0149fe8fda997513f3045640ca5d | 5b9f408c1d4345453b1f854b5f23b7fbb0c0705f1913dc4052c08be45812da9a |

</details>
