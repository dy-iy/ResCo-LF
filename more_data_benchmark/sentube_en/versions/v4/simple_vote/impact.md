# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2476 | 338 |
| LF 覆盖 | 4467 → 5590 | 638 → 796 |
| LF 新增 / 丢失覆盖 | 1128 / 5 | 159 / 1 |
| 聚合输出 | 4455 → 5585 | 636 → 795 |
| 新增 / 丢失输出 | 1135 / 5 | 160 / 1 |
| 预测变化样本 | 1142 | 161 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 55 → 44 | 5 → 4 |
| 概率变化样本 | 1148 | 161 |
| 最大概率差的均值 | 0.050661 | 0.050250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.58% | 49.56% |
| 全量 Macro-F1 | 72.14% | 77.82% |

验证集：修复 160 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_bait_spam | 32 | 5 |
| lf_casual_signal_multiple | 1162 | 179 |
| lf_desire_short_comment | 1016 | 137 |
| lf_short_product_question | 547 | 74 |
| lf_choice_comparison_question | 351 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12012fc7a7fe2122534ef13a5c94a69f8ed89a01bfb8ad8424479139a0dba571 | 83da80c4c70cb8a600bd2b4afd2ba699242eb2b921e4e28de2c47ca05b816b07 |
| results/lf_votes.csv | c1558dd1e6000bb0693d24590b368d7ff91c5d4bbac7b0753d9365655bd0f732 | 5196421021487a74824980c778067f5041f074c03dd7baadd1f284cef848b7bb |
| simple_vote/weak_labels.csv | 413b45b9bc71d5655a3083b6516b1f5c9c1abe54e2bc1416fa3edf0e70e980c7 | 385d53a64cbf52fc4d334a927ae6c994406e9e3d2d15d48a29404ed223494b1a |

</details>
