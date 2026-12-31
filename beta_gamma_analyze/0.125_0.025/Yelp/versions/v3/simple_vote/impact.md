# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 18864 | 2421 |
| LF 覆盖 | 13941 → 21454 | 1783 → 2743 |
| LF 新增 / 丢失覆盖 | 7513 / 0 | 960 / 0 |
| 聚合输出 | 13587 → 20416 | 1740 → 2606 |
| 新增 / 丢失输出 | 7237 / 408 | 920 / 54 |
| 预测变化样本 | 7679 | 978 |
| 类别翻转 | 34 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 2832 | 70 → 354 |
| 概率变化样本 | 9105 | 1154 |
| 最大概率差的均值 | 0.135619 | 0.137798 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 59.95% |
| 全量 Macro-F1 | 55.10% | 69.63% |

验证集：修复 747 · 退化 28 · 新增误标 177


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_mild_underwhelm | 3583 | 455 |
| lf_pos_short_superlative | 1580 | 222 |
| lf_neg_service_narrative | 3394 | 396 |
| lf_pos_tail_glow | 12803 | 1667 |
| lf_neg_tail_contrast | 1938 | 239 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 73f56a578296cb54bfee3e7b7304ce658ded15ce3e497f5498c756468d4480c8 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | d1c5eaab8ff26aeb3c99af15f45cdb8e08d43a001ded209224e0a1049e1f441c |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | 951938302e16ae50e1b53f6089932bc794e1501148c05d474bbf7a06aee67308 |

</details>
