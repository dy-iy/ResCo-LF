# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4747 | 562 |
| LF 覆盖 | 13137 → 13548 | 1634 → 1682 |
| LF 新增 / 丢失覆盖 | 449 / 38 | 50 / 2 |
| 聚合输出 | 12764 → 13204 | 1588 → 1644 |
| 新增 / 丢失输出 | 546 / 106 | 64 / 8 |
| 预测变化样本 | 655 | 72 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 848 → 920 | 115 → 119 |
| 概率变化样本 | 870 | 103 |
| 最大概率差的均值 | 0.015577 | 0.013564 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.76% | 57.60% |
| 全量 Macro-F1 | 67.37% | 68.85% |

验证集：修复 48 · 退化 2 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_strong_review | 322 | 34 |
| lf_neg_lexicon_tail_v2 | 1781 | 230 |
| lf_neg_tail_avoid_verdict | 1013 | 146 |
| lf_neg_plot_craft_lex | 516 | 64 |
| lf_pos_underrated_craft_lex | 1929 | 203 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b8f233caa00003140fa9cbd782a78c40ca79b70573cba26db525982f970508b5 | 8e8e62e2bdfc65d1f52abe192a87aed1531c58c77d3cd08c38cc6abf16ef0d63 |
| results/lf_votes.csv | 1b99508a589fac676d6234a37dc5058081d183757eca92d2d0d929a8a722f6d0 | b32e0bb28a013663f9446bda09feddbf7a92458592d3ca212541c6fe07544afd |
| simple_vote/weak_labels.csv | 5b9f408c1d4345453b1f854b5f23b7fbb0c0705f1913dc4052c08be45812da9a | d98841c461b5898eabc17414b6201def2992e609d854a51925b68ee67c896fb7 |

</details>
