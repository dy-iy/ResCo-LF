# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 162 | 24 |
| LF 覆盖 | 661 → 727 | 90 → 103 |
| LF 新增 / 丢失覆盖 | 68 / 2 | 15 / 2 |
| 聚合输出 | 658 → 721 | 90 → 102 |
| 新增 / 丢失输出 | 70 / 7 | 15 / 3 |
| 预测变化样本 | 77 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 14 | 0 → 1 |
| 概率变化样本 | 82 | 18 |
| 最大概率差的均值 | 0.021512 | 0.034615 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.15% | 36.15% |
| 全量 Macro-F1 | 45.20% | 51.45% |

验证集：修复 14 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_context | 3 | 2 |
| lf_sexist_preference_aversion | 44 | 8 |
| lf_nonsexist_quote_gender_respect | 78 | 6 |
| lf_sexist_group_negative_predicate | 26 | 5 |
| lf_sexist_disclaimer_female_variant | 18 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1d3301e32291927fd2ddc8fbdd9de98fe744e95fd9ea1354df7ae20dd4fd4245 | 16707cc35c01840fa73c1cc30ff3b540f35c1f4d4388bb11e6cb5b3ab3b34064 |
| results/lf_votes.csv | 81dc74895808e190694d11e8dac355c21282e76ee5b75d66fc927bc989c53bbd | 554b4de60448797867b34c5a6b1927212b6d49a12535b0261a302417f6b62fa1 |
| simple_vote/weak_labels.csv | b858d6a7aba4462deaa148f668b75673a78ef38784585c49a4546179ef6fb9c5 | 52c4aee8fce9384d3d9a36b19a21d1e73c8ce0f2132aea63b5568c546e6bc0b0 |

</details>
