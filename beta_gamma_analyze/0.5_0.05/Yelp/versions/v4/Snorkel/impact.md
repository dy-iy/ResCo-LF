# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16449 | 2113 |
| LF 覆盖 | 15726 → 21199 | 2031 → 2714 |
| LF 新增 / 丢失覆盖 | 5476 / 3 | 685 / 2 |
| 聚合输出 | 15726 → 21199 | 2031 → 2714 |
| 新增 / 丢失输出 | 5476 / 3 | 685 / 2 |
| 预测变化样本 | 5842 | 735 |
| 类别翻转 | 363 | 48 |
| 投票未变但聚合预测变化 | 6 | 2 |
| LF 冲突 | 690 → 2033 | 73 → 244 |
| 概率变化样本 | 17205 | 2183 |
| 最大概率差的均值 | 0.106718 | 0.106585 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.37% | 62.42% |
| 全量 Macro-F1 | 64.03% | 71.68% |

验证集：修复 515 · 退化 19 · 新增误标 218


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 94 | 15 |
| lf_pos_warm_lexicon_balance | 13209 | 1724 |
| lf_neg_multi_cue_cumulative | 3124 | 365 |
| lf_neg_tail_lexicon_balance | 1481 | 183 |
| lf_pos_short_multi_aspect | 1944 | 240 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bd9ec194bf7c5c0d684c91f0b0cd40748f0b19f71537e0814492d1aa4e373b4b | a577c9c63b77d15c29f19e0b9e67c57453ba830ff3acdb454d9a697249a73d4e |
| results/lf_votes.csv | 0e9d60a550156b06dafae221721dfe796ae331ceaec091d589a59587abc99e3a | 2c108978ade609569693ad13560210f1308a87bb831bd39126cab1a84321fa43 |
| Snorkel/weak_labels.csv | db185d937e84c6452bcc894938601c583c9487da5684319da12a8fc9374e391b | 1d32771d2a6e4ea76059c7979f620e743bcb96d56bbc6b5d22d75fdb5b18f4bc |

</details>
