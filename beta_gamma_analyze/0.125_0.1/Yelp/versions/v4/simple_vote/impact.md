# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10314 | 1418 |
| LF 覆盖 | 16380 → 18584 | 2065 → 2369 |
| LF 新增 / 丢失覆盖 | 2225 / 21 | 309 / 5 |
| 聚合输出 | 15977 → 18164 | 2020 → 2318 |
| 新增 / 丢失输出 | 2360 / 173 | 324 / 26 |
| 预测变化样本 | 2540 | 352 |
| 类别翻转 | 7 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 777 → 970 | 91 → 120 |
| 概率变化样本 | 2788 | 384 |
| 最大概率差的均值 | 0.041146 | 0.046231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.16% | 55.61% |
| 全量 Macro-F1 | 61.87% | 67.65% |

验证集：修复 288 · 退化 5 · 新增误标 38


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 102 | 18 |
| lf_pos_short_enthusiasm | 4523 | 601 |
| lf_pos_consensus_good | 5149 | 739 |
| lf_neg_final_verdict_lexicon | 1916 | 261 |
| lf_neg_goodfood_badservice | 1324 | 167 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ec7679cc7adfcaa4e1547d9d9a12ebdb72791a8950be9043ba0ed00bca49f767 | 1c3245677d963d653f5d5d8c03eb42a02f90265cee9e32a0e2100e0804f332a1 |
| results/lf_votes.csv | bba65bf44695546611dbddad9ab7d8e7c972fce8b26da7f02148a014b7186910 | 35b643a1a092d59f505b501a2d0e36124b815b87770a2d72d636a820ebdc23e3 |
| simple_vote/weak_labels.csv | d0a207202ae3548cbc759b0f3b52a583a11b99f14671fe603f0c686e4280cdf0 | a7632ea121d8f88675adbd2b3ae6fb04a9b0b0d03042c9dceb51b474fa15fa55 |

</details>
