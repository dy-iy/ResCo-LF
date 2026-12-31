# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 209 | 93 |
| LF 覆盖 | 588 → 620 | 206 → 221 |
| LF 新增 / 丢失覆盖 | 32 / 0 | 15 / 0 |
| 聚合输出 | 588 → 620 | 206 → 221 |
| 新增 / 丢失输出 | 32 / 0 | 15 / 0 |
| 预测变化样本 | 32 | 16 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 16 | 2 → 9 |
| 概率变化样本 | 322 | 120 |
| 最大概率差的均值 | 0.010482 | 0.024079 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.91% | 70.78% |
| 全量 Macro-F1 | 79.45% | 82.93% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_structural_fan_thread_no_promo | 74 | 31 |
| lf_lexicon_value_debate | 15 | 10 |
| lf_lexicon_mentorship_testimony_chain | 126 | 51 |
| lf_lexicon_banter_no_pitch | 23 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6a2ed65002fa3cb8d4ddddac5d70240fffbeb451b47c986f1010384b49e9c855 | 37bd71857baaaf3a2754feb33bb1097b0c6686c221ba6d7860724ffec102f501 |
| results/lf_votes.csv | 042ea4a382eaf8d3d65e5f4365a90190042cf2d24963d3dc4f245a13ed60173e | b1e5c823eccc750fc2d59ca087347655a0f463adcd027e101a94569d08333f05 |
| Snorkel/weak_labels.csv | ef2adaab13dae683e09b00edca4daca150b7142f9599b893a3a8fbbf54248a0d | 3972e1a770b7d49a7faf590e2757b2776690c3ea1f265f31289386ea39c2f85a |

</details>
