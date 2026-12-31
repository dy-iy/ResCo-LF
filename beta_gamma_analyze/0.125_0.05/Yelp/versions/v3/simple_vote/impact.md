# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 19018 | 2466 |
| LF 覆盖 | 13941 → 21431 | 1783 → 2746 |
| LF 新增 / 丢失覆盖 | 7490 / 0 | 963 / 0 |
| 聚合输出 | 13587 → 20621 | 1740 → 2640 |
| 新增 / 丢失输出 | 7424 / 390 | 949 / 49 |
| 预测变化样本 | 7846 | 1001 |
| 类别翻转 | 32 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 1842 | 70 → 236 |
| 概率变化样本 | 8547 | 1088 |
| 最大概率差的均值 | 0.131767 | 0.133979 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 59.34% |
| 全量 Macro-F1 | 55.10% | 67.02% |

验证集：修复 731 · 退化 35 · 新增误标 221


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_short_endorsement | 2748 | 382 |
| lf_neg_complaint_narrative | 2047 | 265 |
| lf_neg_lexicon_discourse | 2700 | 299 |
| lf_neg_mediocre_framing | 1788 | 223 |
| lf_pos_lexicon_discourse | 14170 | 1867 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 41fdc32da841043d17345a736d0315971e213f8d661e64ed08aad38964050bbd |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 3e6536df65848ecee49a789f504e0d8ed9e253917222c87656ad17de3270f452 |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | 8fe126dbf86e50e9f2a3a4faefd72e405c9b010b3d3edd11da7095ea7caa9da0 |

</details>
