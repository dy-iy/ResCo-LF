# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1997 | 306 |
| LF 覆盖 | 3353 → 4691 | 497 → 704 |
| LF 新增 / 丢失覆盖 | 1338 / 0 | 207 / 0 |
| 聚合输出 | 3353 → 4691 | 497 → 704 |
| 新增 / 丢失输出 | 1338 / 0 | 207 / 0 |
| 预测变化样本 | 1384 | 214 |
| 类别翻转 | 46 | 7 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 48 → 174 | 5 → 26 |
| 概率变化样本 | 4691 | 704 |
| 最大概率差的均值 | 0.068140 | 0.072586 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 34.08% |
| 全量 Macro-F1 | 35.66% | 48.18% |

验证集：修复 184 · 退化 3 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise | 696 | 109 |
| lf_scitech_digital_tech | 680 | 108 |
| lf_world_civil_unrest | 139 | 25 |
| lf_world_geopolitics | 171 | 25 |
| lf_scitech_science_body | 412 | 55 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | c7e70c4a4e419cbecd597429b9b1f8c11cdce52e490e7b047a58368a4352e8c1 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 64a918bce4d96f77dfdb1ba18f35d7432d5490aa31abee0bf156d62bdac3ab61 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | eef27158d69e0a3f461e143b3ed819a2c49b243e7c7e21aedfefd596946add20 |

</details>
