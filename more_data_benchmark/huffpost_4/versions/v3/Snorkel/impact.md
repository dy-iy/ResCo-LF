# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3555 | 524 |
| LF 覆盖 | 3353 → 5762 | 497 → 856 |
| LF 新增 / 丢失覆盖 | 2409 / 0 | 359 / 0 |
| 聚合输出 | 3353 → 5762 | 497 → 856 |
| 新增 / 丢失输出 | 2409 / 0 | 359 / 0 |
| 预测变化样本 | 2498 | 375 |
| 类别翻转 | 89 | 16 |
| 投票未变但聚合预测变化 | 12 | 2 |
| LF 冲突 | 48 → 328 | 5 → 49 |
| 概率变化样本 | 5762 | 856 |
| 最大概率差的均值 | 0.153480 | 0.159155 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 39.72% |
| 全量 Macro-F1 | 35.66% | 54.04% |

验证集：修复 294 · 退化 8 · 新增误标 77


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_research_lex | 1937 | 291 |
| lf_world_geopolitics_lex | 573 | 80 |
| lf_business_workforce_lex | 918 | 126 |
| lf_world_justice_protest_lex | 516 | 85 |
| lf_business_founder_profile | 179 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 60fa739ccdf7830da774a688102f5880356c85443d09d49aa5c9e4395c328ae7 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 2cff9c4fdbf950ea7de6b19873d6369728a1648abba8ae9e0688b7c858be1d4a |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | c195a8fad674329df3d67a5eec226545134ec0af3fcecc14729d86691be91a56 |

</details>
