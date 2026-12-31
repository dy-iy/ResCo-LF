# v2 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 387 | 59 |
| LF 覆盖 | 2024 → 2356 | 299 → 340 |
| LF 新增 / 丢失覆盖 | 332 / 0 | 46 / 5 |
| 聚合输出 | 2024 → 2356 | 299 → 340 |
| 新增 / 丢失输出 | 332 / 0 | 46 / 5 |
| 预测变化样本 | 353 | 52 |
| 类别翻转 | 21 | 1 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 7 → 27 | 0 → 3 |
| 概率变化样本 | 2356 | 345 |
| 最大概率差的均值 | 0.003240 | 0.003538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.75% | 14.45% |
| 全量 Macro-F1 | 15.15% | 16.84% |

验证集：修复 35 · 退化 1 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 3 | 5 |
| lf_new_neutral_question_0 | 234 | 25 |
| lf_new_misogynist_hostility_1 | 125 | 22 |
| lf_new_gender_stereotype_1 | 16 | 3 |
| lf_new_women_generalization_1 | 15 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a24f293f84f24730e24588f71f995f18e89d8fb52b3cfe7563771840a0285e63 | e2bde8afd7c099aa0c2b755b9a5e78e735fb863945f1fe7c09fc32f555345125 |
| results/lf_votes.csv | 746ac328926aa8bc121ed142332822ef9b123318ed4991e14969cb50b0d001a9 | c60afa1c3eb653828a4f07db6263b23d58f4388b2b375a782683c95aa5da5646 |
| Snorkel/weak_labels.csv | 1076863c9775d62674b1ace95489a33077ca81773ea2571c8ee620e58018c8da | c81922aa11a3e67473f20b52e1852c80525bf804a5de9ef37a95a96d59f7444f |

</details>
