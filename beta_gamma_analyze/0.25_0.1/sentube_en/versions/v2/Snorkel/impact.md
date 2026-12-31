# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2589 | 388 |
| LF 覆盖 | 961 → 3079 | 77 → 417 |
| LF 新增 / 丢失覆盖 | 2143 / 25 | 346 / 6 |
| 聚合输出 | 961 → 3079 | 77 → 417 |
| 新增 / 丢失输出 | 2143 / 25 | 346 / 6 |
| 预测变化样本 | 2200 | 352 |
| 类别翻转 | 32 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 37 | 2 → 3 |
| 概率变化样本 | 3096 | 422 |
| 最大概率差的均值 | 0.007985 | 0.008041 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 25.09% |
| 全量 Macro-F1 | 12.65% | 35.78% |

验证集：修复 336 · 退化 4 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 37 | 7 |
| lf_giveaway_funnel_structure | 112 | 11 |
| lf_bonus_code_giveaway | 31 | 8 |
| lf_critical_reaction | 788 | 203 |
| lf_personal_opinion_stance | 1854 | 207 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 |

</details>
