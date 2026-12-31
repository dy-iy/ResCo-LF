# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6205 | 759 |
| LF 覆盖 | 21431 → 22235 | 2746 → 2856 |
| LF 新增 / 丢失覆盖 | 1059 / 255 | 138 / 28 |
| 聚合输出 | 20621 → 21436 | 2640 → 2763 |
| 新增 / 丢失输出 | 1440 / 625 | 203 / 80 |
| 预测变化样本 | 2167 | 297 |
| 类别翻转 | 102 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1842 → 2114 | 236 → 273 |
| 概率变化样本 | 2856 | 378 |
| 最大概率差的均值 | 0.037651 | 0.039508 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.34% | 63.87% |
| 全量 Macro-F1 | 67.02% | 72.50% |

验证集：修复 205 · 退化 33 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_discourse | 969 | 113 |
| lf_neg_mixed_tail_balance | 3227 | 391 |
| lf_neg_wait_delay_pattern | 2187 | 296 |
| lf_neg_value_money_lexicon | 934 | 94 |
| lf_neg_staff_treatment_balance | 1066 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 41fdc32da841043d17345a736d0315971e213f8d661e64ed08aad38964050bbd | 1f4920e308b9a78a03147253613b2cf94f4caa383a0322d588c7e6ecf3b235f3 |
| results/lf_votes.csv | 3e6536df65848ecee49a789f504e0d8ed9e253917222c87656ad17de3270f452 | ad12ecd7081a2809efd7356c34a8c87417ff66285168158bde5253a0701b5cf3 |
| simple_vote/weak_labels.csv | 8fe126dbf86e50e9f2a3a4faefd72e405c9b010b3d3edd11da7095ea7caa9da0 | 8827e1394184a53021fcd661a146a343b873ffed16493ec2c2b879435378ee61 |

</details>
