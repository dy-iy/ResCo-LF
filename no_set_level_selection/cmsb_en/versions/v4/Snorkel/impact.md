# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 60 | 14 |
| LF 覆盖 | 726 → 733 | 93 → 98 |
| LF 新增 / 丢失覆盖 | 27 / 20 | 9 / 4 |
| 聚合输出 | 726 → 733 | 93 → 98 |
| 新增 / 丢失输出 | 27 / 20 | 9 / 4 |
| 预测变化样本 | 47 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 20 | 1 → 1 |
| 概率变化样本 | 472 | 73 |
| 最大概率差的均值 | 0.005292 | 0.013314 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.85% | 30.00% |
| 全量 Macro-F1 | 42.49% | 43.57% |

验证集：修复 6 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_topic | 22 | 4 |
| lf_sexist_male_prescription | 5 | 4 |
| lf_sexist_domestic_role | 2 | 2 |
| lf_nonsexist_gender_comparison | 31 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cdd0a1f36fcc9a61f242bd4d29ef167a8c78d84f129c0925fb79dd312e3236cd | ec47b486cd836835b9f608cc13eee68457014cd0d9d71361348a2395facc734d |
| results/lf_votes.csv | 4ea84bedf52026ae2dfc14947bbaf619ec738f47d1cb94a659f76b00c1f9fbee | c2d5174de833c59de9c1cbaff4029d8ea6e04fbd5c023fb2dac78a3947584e5e |
| Snorkel/weak_labels.csv | ef25b6b928f763df78d2d9b485954b89ef66f29259e9d8ba918c16c6d7b4c676 | 6b2f253788faf8cd0af213fd40318d349975a274dd4afb103627ef0d337fdb08 |

</details>
