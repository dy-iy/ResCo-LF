# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4747 | 562 |
| LF 覆盖 | 13137 → 13548 | 1634 → 1682 |
| LF 新增 / 丢失覆盖 | 449 / 38 | 50 / 2 |
| 聚合输出 | 13137 → 13548 | 1634 → 1682 |
| 新增 / 丢失输出 | 449 / 38 | 50 / 2 |
| 预测变化样本 | 897 | 102 |
| 类别翻转 | 410 | 50 |
| 投票未变但聚合预测变化 | 248 | 28 |
| LF 冲突 | 848 → 920 | 115 → 119 |
| 概率变化样本 | 10916 | 1377 |
| 最大概率差的均值 | 0.036521 | 0.033984 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.60% | 58.36% |
| 全量 Macro-F1 | 67.53% | 69.23% |

验证集：修复 67 · 退化 23 · 新增误标 33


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
| Snorkel/metrics.json | 9a84b21eec9ac7ed1f773cf7c6f82cf636318ae047cfdff296fa271937c3cf6f | 6db712688c1f2245fac1b87c0d8fee5af2eed672d6fe02ac98717f50458a3429 |
| results/lf_votes.csv | 1b99508a589fac676d6234a37dc5058081d183757eca92d2d0d929a8a722f6d0 | b32e0bb28a013663f9446bda09feddbf7a92458592d3ca212541c6fe07544afd |
| Snorkel/weak_labels.csv | f09fe7d7fa114719636ef85429d20e3ea726c7edcaec4f0d87f5c7bc3412a930 | 8bde616c2b431cdc7c0f43a2570274d0871f31fae6d077c7ad0534404238adf3 |

</details>
