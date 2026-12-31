# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1432 | 194 |
| LF 覆盖 | 2927 → 3371 | 371 → 432 |
| LF 新增 / 丢失覆盖 | 444 / 0 | 62 / 1 |
| 聚合输出 | 2927 → 3371 | 371 → 432 |
| 新增 / 丢失输出 | 444 / 0 | 62 / 1 |
| 预测变化样本 | 492 | 67 |
| 类别翻转 | 48 | 4 |
| 投票未变但聚合预测变化 | 21 | 1 |
| LF 冲突 | 108 → 143 | 11 → 15 |
| 概率变化样本 | 2721 | 364 |
| 最大概率差的均值 | 0.050559 | 0.051890 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.36% | 33.71% |
| 全量 Macro-F1 | 41.76% | 47.57% |

验证集：修复 58 · 退化 1 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 10 | 2 |
| lf_new_pos_emotional_resonance | 294 | 49 |
| lf_new_neg_execution_failure | 643 | 80 |
| lf_new_pos_rave_superlative | 466 | 63 |
| lf_new_neg_lesser_retread | 73 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c3f8f498f551274d77f274f79af74bc26b8121cd91ce03b672944692b43c19fb | cd099292b55a5ac0139898bf9795812f7a5160cb7c15b9e9cb467364f7ed7431 |
| results/lf_votes.csv | b912695d89006a8524e49eefd9443b7700052582b3ff4b9307a3a8ed753756d1 | 635496c733a686cea35c20bd5a0deaebd0c4256b551508f92754f0c64fba6273 |
| Snorkel/weak_labels.csv | 806f55f8a47511885b0032def9b2d57e47760a66d8df903f3ea2cb4ced907e82 | 8a636166e113a2226a05a94d6d651222a7adefef94d1f03c9941443e6a219172 |

</details>
