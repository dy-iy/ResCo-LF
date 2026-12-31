# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3086 | 442 |
| LF 覆盖 | 2589 → 5158 | 423 → 785 |
| LF 新增 / 丢失覆盖 | 2569 / 0 | 362 / 0 |
| 聚合输出 | 2589 → 5158 | 423 → 785 |
| 新增 / 丢失输出 | 2569 / 0 | 362 / 0 |
| 预测变化样本 | 2579 | 364 |
| 类别翻转 | 10 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 44 | 3 → 3 |
| 概率变化样本 | 4938 | 769 |
| 最大概率差的均值 | 0.006586 | 0.006829 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.53% | 47.88% |
| 全量 Macro-F1 | 38.19% | 54.26% |

验证集：修复 358 · 退化 0 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_conversational_nonquestion | 1567 | 229 |
| lf_obfuscated_domain_claim | 18 | 5 |
| lf_search_hype_funnel | 85 | 6 |
| lf_lol_reaction_casual | 1157 | 182 |
| lf_personal_opinion_lexicon | 548 | 60 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d36784fd42cd189467afccaa437dd41eadc39ec40e272ccc6514846c64ae8e00 | 4516267881fe78cdd331cecfdc7152eb88994a1f0d8739071fde2863fd8ea204 |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | cee09a3557a5107d1982a5c9c8af6fd6ca7a9cff5dcf6ed41b21b6a03dbf0461 |
| Snorkel/weak_labels.csv | cb944385715f33b4577000be8954e76aac2022d15a9a971fe48d859ee3f10fbd | 4fc2ce454fe6181e4e6ab6c7ee785a74a73f5cf32b3ff5927b969becc50c64a6 |

</details>
