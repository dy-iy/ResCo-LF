# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1189 | 187 |
| LF 覆盖 | 5762 → 6094 | 856 → 908 |
| LF 新增 / 丢失覆盖 | 388 / 56 | 62 / 10 |
| 聚合输出 | 5516 → 5833 | 817 → 874 |
| 新增 / 丢失输出 | 431 / 114 | 72 / 15 |
| 预测变化样本 | 546 | 87 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 328 → 367 | 49 → 47 |
| 概率变化样本 | 575 | 89 |
| 最大概率差的均值 | 0.028896 | 0.032877 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.75% | 41.87% |
| 全量 Macro-F1 | 53.46% | 57.04% |

验证集：修复 66 · 退化 8 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_justice_protest_lex | 274 | 40 |
| lf_world_foreign_incident | 344 | 57 |
| lf_sports_video_narrative | 365 | 51 |
| lf_business_tax_econ_lex | 151 | 27 |
| lf_business_small_ops_lex | 127 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 08bf07d97f513aa86a6a1b86fd80d8e10f416954dbf3f20366428c8195ac3ef6 | 84c9efe53db7611660c1d77bc750e9a7837381c7c4a08cc70e75b787deb5f107 |
| results/lf_votes.csv | 2cff9c4fdbf950ea7de6b19873d6369728a1648abba8ae9e0688b7c858be1d4a | f5fce7ee595b763841dabe8e70020baad7b2bc860fdbcfc8720dd1f713dc15c7 |
| simple_vote/weak_labels.csv | 734dd62f0f65dc1e25d764ca3fd0e31ae32a2aebdd44053fe1e11afbe99be494 | 762a5b707bf3925b52d68009b6aeada40d9fa16f4315384fa0d8b1e335f49145 |

</details>
