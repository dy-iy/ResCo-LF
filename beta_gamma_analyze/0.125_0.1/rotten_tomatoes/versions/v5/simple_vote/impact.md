# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 900 | 123 |
| LF 覆盖 | 2923 → 3210 | 356 → 397 |
| LF 新增 / 丢失覆盖 | 290 / 3 | 43 / 2 |
| 聚合输出 | 2863 → 3131 | 350 → 388 |
| 新增 / 丢失输出 | 306 / 38 | 44 / 6 |
| 预测变化样本 | 346 | 51 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 76 → 123 | 9 → 17 |
| 概率变化样本 | 361 | 54 |
| 最大概率差的均值 | 0.020215 | 0.024648 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.04% | 30.89% |
| 全量 Macro-F1 | 40.09% | 44.90% |

验证集：修复 43 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_hedged_dismissal | 9 | 4 |
| lf_neg_craft_deficit_frame | 289 | 37 |
| lf_pos_genre_fun_immersive | 334 | 50 |
| lf_neg_tepid_sarcastic_praise | 300 | 36 |
| lf_neg_aimless_trajectory | 75 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a5ad724a001e9a16b241b28e3c5f6aa807dfe2d6bce15ee9a148afb7073307df | a53a5a640d3531253e4267f47daa658f2219587bc5f4c6365733959df0e35e6e |
| results/lf_votes.csv | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 | 8b2687567b0763aa83cecad0b882141de7d1452226e9f4ed57c4892a362ee31a |
| simple_vote/weak_labels.csv | 7ff67854b7ef2c2689fcaac5c210f4008028365f811a2aa464d976ddb7d12f45 | c8437ba028ac6e50a0744a5afbcb577e1364b3b8661d5f5b28a64a7531e8e12d |

</details>
