# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 139 | 21 |
| LF 覆盖 | 474 → 560 | 64 → 77 |
| LF 新增 / 丢失覆盖 | 88 / 2 | 16 / 3 |
| 聚合输出 | 465 → 549 | 64 → 76 |
| 新增 / 丢失输出 | 92 / 8 | 16 / 4 |
| 预测变化样本 | 100 | 20 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 14 | 0 → 1 |
| 概率变化样本 | 100 | 20 |
| 最大概率差的均值 | 0.026879 | 0.038462 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.38% | 26.15% |
| 全量 Macro-F1 | 31.75% | 40.05% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_women_appreciation | 3 | 3 |
| lf_sexist_generalizing_claim | 77 | 10 |
| lf_nonsexist_simile_banter | 45 | 5 |
| lf_sexist_girl_policing | 2 | 2 |
| lf_sexist_gender_prescription | 19 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a11ee25935b4c542b71a062cf6cfc9697c156d73dbf82e75170debf750c5fd70 | 0900d8bca64afc9079900ab55ea04f3e1695ed4a01b48322b39cfeeec661fb7d |
| results/lf_votes.csv | b04834826659a808f16b66d44f7ad039def4f2859bd32fd3409ebba6dba84863 | bddca47595eb2acbea171450d3e10da72326fead7f014a8b46aae0936f088398 |
| simple_vote/weak_labels.csv | 3bb302fd7ab949f0a03773ae730bc7d77c5d6073630d5101bdeb6ad38ad7fee5 | 2a1f86e0b4da3e5d44ca1fdb55ed0d45d1b52d0dba4edcccc9addca1f181546e |

</details>
