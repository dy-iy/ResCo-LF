# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 900 | 123 |
| LF 覆盖 | 2923 → 3210 | 356 → 397 |
| LF 新增 / 丢失覆盖 | 290 / 3 | 43 / 2 |
| 聚合输出 | 2923 → 3210 | 356 → 397 |
| 新增 / 丢失输出 | 290 / 3 | 43 / 2 |
| 预测变化样本 | 342 | 53 |
| 类别翻转 | 49 | 8 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 76 → 123 | 9 → 17 |
| 概率变化样本 | 2838 | 356 |
| 最大概率差的均值 | 0.030318 | 0.034290 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.14% | 30.99% |
| 全量 Macro-F1 | 40.08% | 44.82% |

验证集：修复 45 · 退化 4 · 新增误标 6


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
| Snorkel/metrics.json | f3488b6ea8f4f6f81255514dcbec9d1f5b40833065566d77c6432daa20ef722e | 25a8a97c18855f014be603b10ab93742674234dfbc45ec0fab48269d0d27222e |
| results/lf_votes.csv | df6e6d68fbc0846711e3daa7abcc6f1967fc7bbc9b3e3d1086c904c3fd770ce0 | 8b2687567b0763aa83cecad0b882141de7d1452226e9f4ed57c4892a362ee31a |
| Snorkel/weak_labels.csv | b3f06f68d49d103386cdb790505728efd8ff6e1e9ba9be88606c04ab549f7b32 | 896f61784bb52df456f34f6ed2a249bcac4cf2f86209eded67039c7ff72aeeaa |

</details>
