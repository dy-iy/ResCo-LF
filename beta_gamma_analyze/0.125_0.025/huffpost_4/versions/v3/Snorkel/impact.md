# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3441 | 492 |
| LF 覆盖 | 3353 → 5664 | 497 → 823 |
| LF 新增 / 丢失覆盖 | 2326 / 15 | 331 / 5 |
| 聚合输出 | 3353 → 5664 | 497 → 823 |
| 新增 / 丢失输出 | 2326 / 15 | 331 / 5 |
| 预测变化样本 | 2388 | 340 |
| 类别翻转 | 47 | 4 |
| 投票未变但聚合预测变化 | 12 | 1 |
| LF 冲突 | 48 → 226 | 5 → 36 |
| 概率变化样本 | 5679 | 828 |
| 最大概率差的均值 | 0.152738 | 0.153759 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 40.04% |
| 全量 Macro-F1 | 35.66% | 54.86% |

验证集：修复 296 · 退化 4 · 新增误标 39


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 31 | 6 |
| lf_business_work_lex | 1827 | 254 |
| lf_world_crisis_rights_lex | 626 | 105 |
| lf_tech_science_mixed_lex | 831 | 117 |
| lf_world_korea_peninsula_geo | 320 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 2bdb4b7edbf8e2dd4dfd7718a34165fdbfd3f975fafce8ba0a29c234ab82d423 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | d81b98b873137f40d4ba2e9a9ef1a91b3caa9d98d8d2705f857e8a3de060d9e5 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | ec357cb6b84913be786eb7192c0c414a9f92e572c83692fcb37c9a15c5038fc2 |

</details>
