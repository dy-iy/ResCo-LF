# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1592 | 230 |
| LF 覆盖 | 2589 → 3784 | 423 → 596 |
| LF 新增 / 丢失覆盖 | 1198 / 3 | 174 / 1 |
| 聚合输出 | 2589 → 3784 | 423 → 596 |
| 新增 / 丢失输出 | 1198 / 3 | 174 / 1 |
| 预测变化样本 | 1207 | 175 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 12 | 3 → 0 |
| 概率变化样本 | 3512 | 565 |
| 最大概率差的均值 | 0.003317 | 0.003311 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.53% | 36.08% |
| 全量 Macro-F1 | 38.19% | 44.40% |

验证集：修复 170 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 4 | 2 |
| lf_review_feedback | 40 | 2 |
| lf_obfuscated_link_cta | 15 | 4 |
| lf_short_lol_reaction | 1030 | 159 |
| lf_product_stance_lexicon | 525 | 64 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d36784fd42cd189467afccaa437dd41eadc39ec40e272ccc6514846c64ae8e00 | 20ffbab6ca659b376746dea399ec471824ae33e8801159ee933b877a66c9b715 |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | 43cb8af735774616a0127fb3ffd63d2dba5e3334e36aa14e74461551caee3a80 |
| Snorkel/weak_labels.csv | cb944385715f33b4577000be8954e76aac2022d15a9a971fe48d859ee3f10fbd | 3d7fa2cb5d856a5f880ca13d822ab8a2e5b16507019e57de17aea6263eae4d21 |

</details>
