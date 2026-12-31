# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2127 | 311 |
| LF 覆盖 | 5347 → 6212 | 757 → 887 |
| LF 新增 / 丢失覆盖 | 865 / 0 | 130 / 0 |
| 聚合输出 | 5347 → 6212 | 757 → 887 |
| 新增 / 丢失输出 | 865 / 0 | 130 / 0 |
| 预测变化样本 | 934 | 140 |
| 类别翻转 | 69 | 10 |
| 投票未变但聚合预测变化 | 13 | 1 |
| LF 冲突 | 212 → 354 | 29 → 51 |
| 概率变化样本 | 5764 | 819 |
| 最大概率差的均值 | 0.059443 | 0.061765 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.55% | 42.83% |
| 全量 Macro-F1 | 50.45% | 57.84% |

验证集：修复 121 · 退化 4 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_foreign_politics | 609 | 88 |
| lf_tech_social_cyber_lex | 393 | 63 |
| lf_business_career_economy_lex | 995 | 141 |
| lf_world_global_signal_lex | 196 | 36 |
| lf_world_casualty_authority | 168 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0ef8e804dd1f1a26f6ab7245a0100251beddb24cce0f0d3c9b3c137583ef58e0 | bbe08aec9d4687fa2248d70cdd185ed761ceaf600546e474969ea7f2a6af0545 |
| results/lf_votes.csv | da880fa783467f15ef2cf55f06917fc5d1f938796271e391ce1b65f6c44d24b4 | 95b208ef159719d037794dc6af86183e793c239dd597b6163e4a0f98cfb16dbd |
| Snorkel/weak_labels.csv | d6a5d24ff31b8f56e293cd115ee4a345e8cc2ba9fb176b67276b20262ff29da6 | 39cac58e25e2d7b67a99ed34ba0d9cc523fa6e5a8e0b4989c4015dae88e0290c |

</details>
