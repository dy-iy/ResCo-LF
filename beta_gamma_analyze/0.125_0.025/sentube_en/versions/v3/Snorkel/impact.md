# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1992 | 341 |
| LF 覆盖 | 2589 → 4058 | 423 → 679 |
| LF 新增 / 丢失覆盖 | 1470 / 1 | 256 / 0 |
| 聚合输出 | 2589 → 4058 | 423 → 679 |
| 新增 / 丢失输出 | 1470 / 1 | 256 / 0 |
| 预测变化样本 | 1475 | 256 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 17 | 3 → 1 |
| 概率变化样本 | 3766 | 640 |
| 最大概率差的均值 | 0.004128 | 0.004392 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.53% | 41.26% |
| 全量 Macro-F1 | 38.19% | 47.12% |

验证集：修复 252 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_review_feedback | 36 | 2 |
| lf_laughter_banter | 1342 | 221 |
| lf_search_promo_funnel | 75 | 5 |
| lf_obfuscated_domain_link | 8 | 2 |
| lf_car_opinion_rich | 627 | 134 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d36784fd42cd189467afccaa437dd41eadc39ec40e272ccc6514846c64ae8e00 | 63148110256f49f456007a398473a759ede6ca91b9c3cadbc6f03ec60fe987e9 |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | 5b258959c752a1c563a8eb358bb39bb463f8daf474a3e17cb08aa72b0150bb77 |
| Snorkel/weak_labels.csv | cb944385715f33b4577000be8954e76aac2022d15a9a971fe48d859ee3f10fbd | 8b18b2024e2fd7e5e9a4161776034016b95d232f3247e353edf12d65053bc518 |

</details>
