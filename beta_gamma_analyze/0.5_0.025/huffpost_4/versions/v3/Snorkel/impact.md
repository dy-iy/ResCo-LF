# v1 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2820 | 386 |
| LF 覆盖 | 3353 → 5347 | 497 → 757 |
| LF 新增 / 丢失覆盖 | 1994 / 0 | 260 / 0 |
| 聚合输出 | 3353 → 5347 | 497 → 757 |
| 新增 / 丢失输出 | 1994 / 0 | 260 / 0 |
| 预测变化样本 | 2080 | 271 |
| 类别翻转 | 86 | 11 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 48 → 212 | 5 → 29 |
| 概率变化样本 | 5347 | 757 |
| 最大概率差的均值 | 0.146192 | 0.142119 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.37% | 36.55% |
| 全量 Macro-F1 | 35.66% | 50.45% |

验证集：修复 232 · 退化 5 · 新增误标 39


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_workplace_lex | 955 | 132 |
| lf_world_crisis_authorities | 367 | 52 |
| lf_science_biology_ancient | 1140 | 147 |
| lf_world_korea_security | 122 | 20 |
| lf_business_banking_regulation | 773 | 111 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c0806ca23340142e1f99825299da39af1dad2f7c7f60038fb7360202d62c447 | 0ef8e804dd1f1a26f6ab7245a0100251beddb24cce0f0d3c9b3c137583ef58e0 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | da880fa783467f15ef2cf55f06917fc5d1f938796271e391ce1b65f6c44d24b4 |
| Snorkel/weak_labels.csv | a770506d94202d28a2fbdd451d94c42bfe11a155614c56cd64e62eb510be6a2a | d6a5d24ff31b8f56e293cd115ee4a345e8cc2ba9fb176b67276b20262ff29da6 |

</details>
