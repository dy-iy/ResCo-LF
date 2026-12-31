# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1576 | 229 |
| LF 覆盖 | 3353 → 4426 | 497 → 654 |
| LF 新增 / 丢失覆盖 | 1073 / 0 | 157 / 0 |
| 聚合输出 | 3353 → 4426 | 497 → 654 |
| 新增 / 丢失输出 | 1073 / 0 | 157 / 0 |
| 预测变化样本 | 1115 | 161 |
| 类别翻转 | 42 | 4 |
| 投票未变但聚合预测变化 | 6 | 1 |
| LF 冲突 | 48 → 133 | 5 → 13 |
| 概率变化样本 | 4426 | 654 |
| 最大概率差的均值 | 0.048014 | 0.048795 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 31.88% |
| 全量 Macro-F1 | 35.66% | 46.16% |

验证集：修复 141 · 退化 1 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_platform_science | 747 | 106 |
| lf_world_unrest_rights | 202 | 34 |
| lf_world_korea_peninsula | 113 | 18 |
| lf_business_founder_marketing | 289 | 36 |
| lf_business_jobs_market | 254 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 49dc58797b65008aeb149494acdaa9a9f45630ee57fb703a98ca884031a593ad |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 70fdfc114f04004ec5abd155d103f51ca9ccdf8f4a1d7db6af5cac34073d5961 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 0a901e0a4cbf9dc7f751a305aff7a15e020946c21ca7f4ae1446016165a33ab2 |

</details>
