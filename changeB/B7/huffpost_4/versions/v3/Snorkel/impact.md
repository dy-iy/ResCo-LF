# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3600 | 507 |
| LF 覆盖 | 3353 → 5897 | 497 → 853 |
| LF 新增 / 丢失覆盖 | 2550 / 6 | 359 / 3 |
| 聚合输出 | 3353 → 5897 | 497 → 853 |
| 新增 / 丢失输出 | 2550 / 6 | 359 / 3 |
| 预测变化样本 | 2647 | 374 |
| 类别翻转 | 91 | 12 |
| 投票未变但聚合预测变化 | 12 | 2 |
| LF 冲突 | 48 → 224 | 5 → 32 |
| 概率变化样本 | 5903 | 856 |
| 最大概率差的均值 | 0.196425 | 0.197431 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 40.37% |
| 全量 Macro-F1 | 35.66% | 55.68% |

验证集：修复 305 · 退化 7 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 16 | 6 |
| lf_world_state_authority | 802 | 121 |
| lf_business_workplace_lexicon | 1059 | 141 |
| lf_scitech_digital_science | 1460 | 202 |
| lf_world_crisis_lexicon | 802 | 113 |
| lf_business_founder_org | 413 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 8ed07d89c850b424c73494ff83bbe052ba8d5dda101ab9082455677e6342d50a |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 8991c5363f58ad59f79bb9333a8f87e5ecf8ff8ee8e76836ce75b26008391944 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 9fb7530758dfee39dd323a60cd5c1d3603e170e5a75c104ccd363916e6338242 |

</details>
