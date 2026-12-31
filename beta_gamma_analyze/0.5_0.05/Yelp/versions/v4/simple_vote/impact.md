# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16449 | 2113 |
| LF 覆盖 | 15726 → 21199 | 2031 → 2714 |
| LF 新增 / 丢失覆盖 | 5476 / 3 | 685 / 2 |
| 聚合输出 | 15364 → 20312 | 1990 → 2603 |
| 新增 / 丢失输出 | 5565 / 617 | 691 / 78 |
| 预测变化样本 | 6201 | 773 |
| 类别翻转 | 19 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 690 → 2033 | 73 → 244 |
| 概率变化样本 | 7035 | 868 |
| 最大概率差的均值 | 0.105357 | 0.105400 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.79% | 60.24% |
| 全量 Macro-F1 | 63.64% | 69.88% |

验证集：修复 494 · 退化 59 · 新增误标 201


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
| simple_vote/metrics.json | e9b7a760053e9b2c0cd486aeb6e5da869a586ccd5b77464982f3711e7e1016bf | 5d5ed21a265d45fa5d02508be0b5b5b737bbd8722d42bec48da3f2b13b245c16 |
| results/lf_votes.csv | 0e9d60a550156b06dafae221721dfe796ae331ceaec091d589a59587abc99e3a | 2c108978ade609569693ad13560210f1308a87bb831bd39126cab1a84321fa43 |
| simple_vote/weak_labels.csv | 685b10b4b10835a6da21df8634a4478e5568462e84d52b507ed4423c198cbf60 | e5c443df9db6c0bae68efe129364fb439ae5edd2a591e1467f13b7d1548d1b33 |

</details>
