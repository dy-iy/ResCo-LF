# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 296 | 40 |
| LF 覆盖 | 329 → 466 | 41 → 64 |
| LF 新增 / 丢失覆盖 | 137 / 0 | 23 / 0 |
| 聚合输出 | 327 → 463 | 41 → 63 |
| 新增 / 丢失输出 | 136 / 0 | 22 / 0 |
| 预测变化样本 | 136 | 22 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 4 | 0 → 1 |
| 概率变化样本 | 136 | 22 |
| 最大概率差的均值 | 0.037118 | 0.042308 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.46% | 20.00% |
| 全量 Macro-F1 | 23.03% | 32.20% |

验证集：修复 17 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_firstperson_aversion | 18 | 6 |
| lf_sexist_manliness_policing | 17 | 4 |
| lf_sexist_should_domestic | 27 | 4 |
| lf_nonsexist_no_women_day_tags | 237 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fefc92f04e020f837cd0f07eca0761fa3d7b5a96bcdf21f6c536844973707829 | 65c2b5ecbe9dc4bb78519dc66fbd602470f1f05be0661eb5fb48c70bc35120ef |
| results/lf_votes.csv | 242b027f9d32dfbebb8d6c5ec938d0f9a636921db24b0bae586b6a56e1cfcd68 | be115c110312437c9ace42a4531d73cc998bd105900e3a60312c7705f67c4847 |
| simple_vote/weak_labels.csv | fe22cc0c7c2e54923495fcf6020dc465db151f00223bdf7a7ccbf2ee7dbc4f8f | 81bacaa96748ad091d4a50eba0815d926ef957d905a8fc4f1bf0726fe9c37a30 |

</details>
