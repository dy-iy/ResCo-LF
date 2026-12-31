# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1039 | 136 |
| LF 覆盖 | 5617 → 5761 | 811 → 839 |
| LF 新增 / 丢失覆盖 | 144 / 0 | 28 / 0 |
| 聚合输出 | 5605 → 5744 | 811 → 839 |
| 新增 / 丢失输出 | 144 / 5 | 28 / 0 |
| 预测变化样本 | 149 | 28 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 49 → 56 | 2 → 2 |
| 概率变化样本 | 152 | 28 |
| 最大概率差的均值 | 0.006635 | 0.008739 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.62% | 52.37% |
| 全量 Macro-F1 | 79.07% | 83.18% |

验证集：修复 28 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_price_listing_spam | 33 | 9 |
| lf_short_emphasis_reaction | 254 | 47 |
| lf_mixed_sentiment_comment | 755 | 80 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a6881a6819779f18ac31922aa35dffb41b58eadfc5d05ab28ae95d41ef11c3bc | 6e3d9e857b8ae89b054b3ad74e47b01c2ef97c803191f0293c964276daa2d812 |
| results/lf_votes.csv | 5f3671655f236191c18f12b461c0b786dace659c8ad2d358efdd9df48ab8b43f | d97b28cb04798b2c3e3ec530fbe660935202cea412ea0039345ad65a3610e8a7 |
| simple_vote/weak_labels.csv | 856df65195bdc89ff3341c41ffc75daa37e546a039d2b3eac9041f34b0083a3d | b7cb1903829d895153eb0cfc9b85ab3a8612496c3561d6b673638329502363d6 |

</details>
