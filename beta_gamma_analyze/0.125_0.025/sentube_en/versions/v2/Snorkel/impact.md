# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1951 | 376 |
| LF 覆盖 | 961 → 2589 | 77 → 423 |
| LF 新增 / 丢失覆盖 | 1652 / 24 | 350 / 4 |
| 聚合输出 | 961 → 2589 | 77 → 423 |
| 新增 / 丢失输出 | 1652 / 24 | 350 / 4 |
| 预测变化样本 | 1724 | 355 |
| 类别翻转 | 48 | 1 |
| 投票未变但聚合预测变化 | 11 | 1 |
| LF 冲突 | 37 → 40 | 2 → 3 |
| 概率变化样本 | 2606 | 426 |
| 最大概率差的均值 | 0.007164 | 0.008022 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 25.53% |
| 全量 Macro-F1 | 12.65% | 38.19% |

验证集：修复 341 · 退化 2 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 37 | 7 |
| lf_giveaway_funnel_structure | 112 | 11 |
| lf_bonus_code_giveaway | 31 | 8 |
| lf_critical_reaction | 788 | 203 |
| lf_conversational_question | 1079 | 180 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | d36784fd42cd189467afccaa437dd41eadc39ec40e272ccc6514846c64ae8e00 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | cb944385715f33b4577000be8954e76aac2022d15a9a971fe48d859ee3f10fbd |

</details>
