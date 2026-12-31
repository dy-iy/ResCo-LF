# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1189 | 187 |
| LF 覆盖 | 5762 → 6094 | 856 → 908 |
| LF 新增 / 丢失覆盖 | 388 / 56 | 62 / 10 |
| 聚合输出 | 5762 → 6094 | 856 → 908 |
| 新增 / 丢失输出 | 388 / 56 | 62 / 10 |
| 预测变化样本 | 527 | 84 |
| 类别翻转 | 83 | 12 |
| 投票未变但聚合预测变化 | 7 | 1 |
| LF 冲突 | 328 → 367 | 49 → 47 |
| 概率变化样本 | 6117 | 911 |
| 最大概率差的均值 | 0.044414 | 0.047575 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.72% | 42.94% |
| 全量 Macro-F1 | 54.04% | 57.83% |

验证集：修复 67 · 退化 7 · 新增误标 4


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
| Snorkel/metrics.json | 60fa739ccdf7830da774a688102f5880356c85443d09d49aa5c9e4395c328ae7 | c2a81a221943f77d53ce0cde61be3aafdccc02171a26e77829cb6d0b426039b2 |
| results/lf_votes.csv | 2cff9c4fdbf950ea7de6b19873d6369728a1648abba8ae9e0688b7c858be1d4a | f5fce7ee595b763841dabe8e70020baad7b2bc860fdbcfc8720dd1f713dc15c7 |
| Snorkel/weak_labels.csv | c195a8fad674329df3d67a5eec226545134ec0af3fcecc14729d86691be91a56 | 25183ed228524b2e345117752dd3503237a8c7a34c6a83d77358c3c9067f0cb4 |

</details>
