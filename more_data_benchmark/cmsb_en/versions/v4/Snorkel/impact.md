# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 104 | 20 |
| LF 覆盖 | 615 → 630 | 81 → 88 |
| LF 新增 / 丢失覆盖 | 38 / 23 | 10 / 3 |
| 聚合输出 | 615 → 630 | 81 → 88 |
| 新增 / 丢失输出 | 38 / 23 | 10 / 3 |
| 预测变化样本 | 64 | 13 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 8 → 7 | 0 → 0 |
| 概率变化样本 | 625 | 88 |
| 最大概率差的均值 | 0.019134 | 0.026621 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.62% | 26.92% |
| 全量 Macro-F1 | 37.37% | 40.00% |

验证集：修复 8 · 退化 2 · 新增误标 2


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
| Snorkel/metrics.json | 65c528c5c3123ee3e8af551940e293f076e4a62bd2cac55006315d3f782f1eb1 | f2f9a93fc0ebb606454cfb3e5b976c878893a269a1f9e2a1e4f9e89947717f19 |
| results/lf_votes.csv | 57ef12c156f6c0027d82ba7bfaec1d24527dcd74646747be83c7a460c8140303 | 341ac4545b5138787a10a4de906554e8ced8c798cacdabfbe25df3647c8b5135 |
| Snorkel/weak_labels.csv | ff42be5499644c626f3d3295bb2a51dd0d38d4be067568696369ffa54ea8f0e4 | af9650e837984f3a6c4cd537971963c98f4bdb7df8a4e6df4dfef5da4a13b070 |

</details>
