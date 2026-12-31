# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1059 | 152 |
| LF 覆盖 | 4452 → 4818 | 657 → 706 |
| LF 新增 / 丢失覆盖 | 384 / 18 | 53 / 4 |
| 聚合输出 | 4452 → 4818 | 657 → 706 |
| 新增 / 丢失输出 | 384 / 18 | 53 / 4 |
| 预测变化样本 | 427 | 64 |
| 类别翻转 | 25 | 7 |
| 投票未变但聚合预测变化 | 8 | 2 |
| LF 冲突 | 151 → 174 | 25 → 27 |
| 概率变化样本 | 4830 | 710 |
| 最大概率差的均值 | 0.040340 | 0.039480 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.97% | 33.71% |
| 全量 Macro-F1 | 43.72% | 48.54% |

验证集：修复 55 · 退化 4 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_events | 28 | 8 |
| lf_world_foreign_incident | 411 | 67 |
| lf_world_intl_institutions | 201 | 23 |
| lf_tech_science_lexicon | 257 | 35 |
| lf_sports_roster_moves | 202 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e21671ccc781a3b5119f28ac75cfa8feb80119b47b444e28442de0f80f87f598 | 992e0304d2054bc207656afe519cb4b03901b17d60a631e7007d1a0a42b16e47 |
| results/lf_votes.csv | e30455de2cbc7c450b1b68778f0fed14a1a9c8b9efaa235e97a78cdc735202b8 | 38d1c62aa0bd215b4c5f6f9da817d6c9c48e2a31c61590aa69cb008a83a831b4 |
| Snorkel/weak_labels.csv | 4278d8a455fc249d4e562cab23afdf045a1188a43e53b65a613644d965b8a908 | 549d9ae86c94292ab64c54642ee3e2fed4dadc125d0c395c61260cb601724213 |

</details>
