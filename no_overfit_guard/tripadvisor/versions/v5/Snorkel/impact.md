# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2645 | 374 |
| LF 覆盖 | 11214 → 11430 | 1627 → 1652 |
| LF 新增 / 丢失覆盖 | 227 / 11 | 26 / 1 |
| 聚合输出 | 11214 → 11430 | 1627 → 1652 |
| 新增 / 丢失输出 | 227 / 11 | 26 / 1 |
| 预测变化样本 | 377 | 42 |
| 类别翻转 | 139 | 15 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 1453 → 1965 | 211 → 282 |
| 概率变化样本 | 2456 | 353 |
| 最大概率差的均值 | 0.022659 | 0.019094 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.17% | 84.59% |
| 全量 Macro-F1 | 80.81% | 83.41% |

验证集：修复 29 · 退化 3 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 268 | 32 |
| lf_neg_hygiene_comfort_lexbal | 1777 | 260 |
| lf_neg_overall_verdict_tail_lexbal | 851 | 120 |
| lf_neg_no_resolution_pattern | 138 | 20 |
| lf_neg_multiaspect_net_lexbal | 401 | 67 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 64ccaac31ece0abe5f08b2edb7d07f900b39cc2f6bfa660ce3bb14dc494612b2 | 638af4a6395caa1e2badb91b1d986694533d1d178cbb840ac83f7da9b584b6a0 |
| results/lf_votes.csv | ac4ac9981cb48ba71f43dab6dac58a1f87ca7b0b76cc7eb8f7cc373d62c2a420 | 282a0ec26f513398873ea941c31fa96317f4318cc7722ee517e98d92a280ce91 |
| Snorkel/weak_labels.csv | 72ad85306e4749a064b75999bdfc25714bb5da62a667d12a8b562520861fd391 | aa94b5ad712dba9f2a17f8c7b5003c0366350b748cdbb1793d2cea9aba7a56ae |

</details>
