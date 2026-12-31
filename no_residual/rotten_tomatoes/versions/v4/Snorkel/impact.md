# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 256 | 39 |
| LF 覆盖 | 2875 → 2927 | 370 → 371 |
| LF 新增 / 丢失覆盖 | 75 / 23 | 9 / 8 |
| 聚合输出 | 2875 → 2927 | 370 → 371 |
| 新增 / 丢失输出 | 75 / 23 | 9 / 8 |
| 预测变化样本 | 115 | 21 |
| 类别翻转 | 17 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 108 → 108 | 13 → 11 |
| 概率变化样本 | 2278 | 310 |
| 最大概率差的均值 | 0.008373 | 0.012505 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.89% | 28.36% |
| 全量 Macro-F1 | 41.00% | 41.76% |

验证集：修复 6 · 退化 1 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 12 | 6 |
| lf_pos_lexicon_balance | 13 | 6 |
| lf_new_pos_praise_tail | 58 | 11 |
| lf_new_neg_sarcasm_mock | 27 | 10 |
| lf_new_neg_limited_framing | 154 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4ad758572455dfc3a467f82368d2ba66d1a85e73093ae7732eb0b0b5c9abb1b4 | c3f8f498f551274d77f274f79af74bc26b8121cd91ce03b672944692b43c19fb |
| results/lf_votes.csv | aae576bd151af5147c9c3e7c2d98e8491eaa856caef27ae9d3e75d95abce6948 | b912695d89006a8524e49eefd9443b7700052582b3ff4b9307a3a8ed753756d1 |
| Snorkel/weak_labels.csv | 046457f897357192dc4df2c9f7980ea7acfca3eb4c37bcacd00dc8a7048479f9 | 806f55f8a47511885b0032def9b2d57e47760a66d8df903f3ea2cb4ced907e82 |

</details>
