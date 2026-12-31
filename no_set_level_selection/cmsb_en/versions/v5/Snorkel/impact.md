# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 123 | 24 |
| LF 覆盖 | 733 → 786 | 98 → 110 |
| LF 新增 / 丢失覆盖 | 57 / 4 | 14 / 2 |
| 聚合输出 | 733 → 786 | 98 → 110 |
| 新增 / 丢失输出 | 57 / 4 | 14 / 2 |
| 预测变化样本 | 63 | 16 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 24 | 1 → 1 |
| 概率变化样本 | 590 | 91 |
| 最大概率差的均值 | 0.016695 | 0.021411 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 35.38% |
| 全量 Macro-F1 | 43.57% | 49.69% |

验证集：修复 14 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 6 | 2 |
| lf_sexist_analogy_role | 10 | 6 |
| lf_sexist_hashtag_disclaimer | 46 | 5 |
| lf_sexist_preference_rejection | 22 | 4 |
| lf_nonsexist_quote_aphorism | 40 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ec47b486cd836835b9f608cc13eee68457014cd0d9d71361348a2395facc734d | 5d61e6da3355e4b69102de1f54b9ec2b55cf35b48f564b8f6998d8eda636b06f |
| results/lf_votes.csv | c2d5174de833c59de9c1cbaff4029d8ea6e04fbd5c023fb2dac78a3947584e5e | aed05427363b45840e6ae8996a2eeb9a1206430991413e21a1f8545b9a9a6542 |
| Snorkel/weak_labels.csv | 6b2f253788faf8cd0af213fd40318d349975a274dd4afb103627ef0d337fdb08 | 808404b345d10e79bb5aaccb13987d09520cf3403113ef91fc75f5eef3196bb9 |

</details>
