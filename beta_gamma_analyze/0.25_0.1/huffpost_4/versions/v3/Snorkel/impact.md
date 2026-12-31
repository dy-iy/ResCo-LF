# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2725 | 370 |
| LF 覆盖 | 3353 → 5069 | 497 → 717 |
| LF 新增 / 丢失覆盖 | 1727 / 11 | 223 / 3 |
| 聚合输出 | 3353 → 5069 | 497 → 717 |
| 新增 / 丢失输出 | 1727 / 11 | 223 / 3 |
| 预测变化样本 | 1799 | 234 |
| 类别翻转 | 61 | 8 |
| 投票未变但聚合预测变化 | 12 | 1 |
| LF 冲突 | 48 → 192 | 5 → 26 |
| 概率变化样本 | 5080 | 720 |
| 最大概率差的均值 | 0.118068 | 0.115817 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 34.68% |
| 全量 Macro-F1 | 35.66% | 48.78% |

验证集：修复 195 · 退化 3 · 新增误标 36


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 17 | 4 |
| lf_business_enterprise_lex | 1251 | 187 |
| lf_world_crossborder_lex | 561 | 70 |
| lf_tech_science_lex | 908 | 116 |
| lf_world_rights_crisis | 174 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | d1c2b71a0c0c30904f5481995847a5a8027239e819852f3b8dcd31c47787cce8 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 31b7edf6f1fba3cc768d746b70bdc59a2c88528bda7e2bf7c3d5f16c72c6eb9f |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | 9e7c2a1052d0591fa036f01e8dd01f420cb1ee29562592fb96293210812ae58b |

</details>
