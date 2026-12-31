# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4838 | 599 |
| LF 覆盖 | 18584 → 19247 | 2369 → 2444 |
| LF 新增 / 丢失覆盖 | 697 / 34 | 77 / 2 |
| 聚合输出 | 18164 → 18795 | 2318 → 2388 |
| 新增 / 丢失输出 | 764 / 133 | 87 / 17 |
| 预测变化样本 | 902 | 104 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 970 → 1050 | 120 → 136 |
| 概率变化样本 | 1079 | 139 |
| 最大概率差的均值 | 0.014850 | 0.014272 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.61% | 57.34% |
| 全量 Macro-F1 | 67.65% | 69.24% |

验证集：修复 75 · 退化 9 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 84 | 10 |
| lf_neg_dismissal_pattern | 237 | 34 |
| lf_neg_value_mismatch_lexicon | 1384 | 146 |
| lf_neg_postbut_verdict_lexicon | 1481 | 159 |
| lf_pos_fresh_quality_lexicon | 2173 | 300 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1c3245677d963d653f5d5d8c03eb42a02f90265cee9e32a0e2100e0804f332a1 | 0858b2fccab3e740b3b143dcfa3e498596e60ecb2f7d4adfd28921615220abb0 |
| results/lf_votes.csv | 35b643a1a092d59f505b501a2d0e36124b815b87770a2d72d636a820ebdc23e3 | dc4fbbc98e72c0844da409a9a4b63c619e3e4d9177d3aa6fb9b1ddc4fac61a96 |
| simple_vote/weak_labels.csv | a7632ea121d8f88675adbd2b3ae6fb04a9b0b0d03042c9dceb51b474fa15fa55 | 8bea426eefb6cf0523b2327aa7d8ed56b92bdc8f658e5636d4c02e96a555fcd8 |

</details>
