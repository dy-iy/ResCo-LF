# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7842 | 935 |
| LF 覆盖 | 40069 → 43216 | 4978 → 5388 |
| LF 新增 / 丢失覆盖 | 3733 / 586 | 464 / 54 |
| 聚合输出 | 40069 → 43216 | 4978 → 5388 |
| 新增 / 丢失输出 | 3733 / 586 | 464 / 54 |
| 预测变化样本 | 5006 | 596 |
| 类别翻转 | 687 | 78 |
| 投票未变但聚合预测变化 | 54 | 3 |
| LF 冲突 | 1978 → 2092 | 203 → 216 |
| 概率变化样本 | 43802 | 5442 |
| 最大概率差的均值 | 0.036150 | 0.035283 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.53% | 40.12% |
| 全量 Macro-F1 | 51.63% | 55.35% |

验证集：修复 469 · 退化 39 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1015 | 112 |
| lf_sports_team_league_news | 1853 | 267 |
| lf_scitech_telecom_security | 2952 | 327 |
| lf_business_pharma_drug | 450 | 77 |
| lf_business_labor_employment | 1660 | 166 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5a6f69bb6001c57b8431195b837a0b8f2b1d86adc65aee6072d349171110335b | 599bb695d486db50cdf0ce4514d3197c89cce9f4a30ba79088249de10d5c0a7d |
| results/lf_votes.csv | 1dbd509a918d6ba2f2a4cd33089d09313e864f0fc533d296b389c11cd802c31a | 6a467e26defefaf365bc84222a9046f40eca3d234c771b6c9030f62812de889c |
| Snorkel/weak_labels.csv | 48c5be7b822a4f6077e41feb5fa7b3f53ce2b1aa692f72cc19b2809907d0f680 | d3bfd09c47f32b90c95382efff080fce116f51beabc9c17f4d84b5e6e8da6c72 |

</details>
