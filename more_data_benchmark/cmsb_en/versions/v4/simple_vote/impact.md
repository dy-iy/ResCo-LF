# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 104 | 20 |
| LF 覆盖 | 615 → 630 | 81 → 88 |
| LF 新增 / 丢失覆盖 | 38 / 23 | 10 / 3 |
| 聚合输出 | 607 → 624 | 81 → 88 |
| 新增 / 丢失输出 | 41 / 24 | 10 / 3 |
| 预测变化样本 | 65 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 7 | 0 → 0 |
| 概率变化样本 | 65 | 13 |
| 最大概率差的均值 | 0.017645 | 0.025000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.46% | 31.54% |
| 全量 Macro-F1 | 42.12% | 45.97% |

验证集：修复 9 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_tv_reality_fandom | 25 | 3 |
| lf_new_sexist_prescriptive_roles | 9 | 4 |
| lf_new_nonsexist_quote_gender_moral | 54 | 10 |
| lf_new_sexist_group_negative_general | 14 | 2 |
| lf_new_nonsexist_meta_sexism_discourse | 2 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bc8338386232dd5102a468c3df0348c92cedd8c3fc45cf7309b816299414bf02 | 37c7d6dd7da04d6dd3c8a2198f527120b44f671124f4842cb0c30d60b416d55d |
| results/lf_votes.csv | 57ef12c156f6c0027d82ba7bfaec1d24527dcd74646747be83c7a460c8140303 | 341ac4545b5138787a10a4de906554e8ced8c798cacdabfbe25df3647c8b5135 |
| simple_vote/weak_labels.csv | 9f3fb808e5a29a89966a61275e1b916ad72f6c5ed17463f5525677b2b0d46820 | 0609f78aa0c6079dd9d0db36b9777f49863597194a179048c47eb26add9b4a77 |

</details>
