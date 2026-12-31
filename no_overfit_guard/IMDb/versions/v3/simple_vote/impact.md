# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10172 | 1243 |
| LF 覆盖 | 7580 → 13543 | 970 → 1670 |
| LF 新增 / 丢失覆盖 | 5963 / 0 | 700 / 0 |
| 聚合输出 | 7396 → 13190 | 944 → 1626 |
| 新增 / 丢失输出 | 6026 / 232 | 713 / 31 |
| 预测变化样本 | 6310 | 753 |
| 类别翻转 | 52 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 332 → 727 | 52 → 101 |
| 概率变化样本 | 6448 | 772 |
| 最大概率差的均值 | 0.157646 | 0.150500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.04% | 54.68% |
| 全量 Macro-F1 | 49.42% | 64.46% |

验证集：修复 544 · 退化 28 · 新增误标 178


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_turnaround_net | 8023 | 963 |
| lf_pos_craft_emotion_lex | 5479 | 657 |
| lf_neg_disappoint_drag_lex | 971 | 123 |
| lf_neg_incoherent_mess_lex | 178 | 29 |
| lf_pos_critics_reversal | 589 | 78 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4dd73bf5248481ff3491858dd89f1d2bd6c1a26cd5f20969ba0cdaa34f8f678f | 81449d78bc3b79be09386f29a41bfa53762467cbe75d4dee38da5bf066f45d52 |
| results/lf_votes.csv | 5eec199997233a45c97fbeee6ce5c9e6e60241fbfd1449950f158e7ad0143475 | 10058d7c8bc58d49d3ec0b4a22fe0db3cbbe3f4077cec996cac87376bc38c5fa |
| simple_vote/weak_labels.csv | a2f150d1d9c6aaa4d1f790b1e47a761d4fb0a1db84c1201b2799915025b88bd7 | d3c34064f616c71bcd86cc6195dbd14d131b0149fe8fda997513f3045640ca5d |

</details>
