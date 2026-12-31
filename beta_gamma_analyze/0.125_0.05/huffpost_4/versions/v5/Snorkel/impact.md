# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2076 | 317 |
| LF 覆盖 | 5292 → 5935 | 776 → 887 |
| LF 新增 / 丢失覆盖 | 643 / 0 | 111 / 0 |
| 聚合输出 | 5292 → 5935 | 776 → 887 |
| 新增 / 丢失输出 | 643 / 0 | 111 / 0 |
| 预测变化样本 | 730 | 125 |
| 类别翻转 | 87 | 14 |
| 投票未变但聚合预测变化 | 13 | 1 |
| LF 冲突 | 176 → 257 | 24 → 39 |
| 概率变化样本 | 5850 | 876 |
| 最大概率差的均值 | 0.069086 | 0.077001 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.63% | 42.30% |
| 全量 Macro-F1 | 53.07% | 57.12% |

验证集：修复 96 · 退化 9 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_economy_workforce_lex | 939 | 153 |
| lf_world_crisis_governance_lex | 674 | 99 |
| lf_scitech_nature_archaeology_lex | 197 | 29 |
| lf_biz_question_advice_struct | 177 | 23 |
| lf_biz_career_leadership_lex | 304 | 53 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3e0a19cd7b7ce4888ba8b7f4bd599e3eb713c23b1259437e0e84f2aeafed68ac | 64874452d5e2dd0e872db88d125ab0d41cb1c4e18915b3f4e0a3b0579d3c67dc |
| results/lf_votes.csv | 8df40fc5098d0153e85909ca6ffa4ccef8973e3c22239b76504443b582dc11cf | 0f3cb7ab009e68640a966e7706b4417a1e41c835179577af10ea252b15c1c662 |
| Snorkel/weak_labels.csv | 1adae54462780d3cd73153b59e7ee66ff0caf251d0abfc46238d52fa77be22ff | 1087a01513aae702c610f1b3d4e3a3d1a4cc4b0e8d247e1f828d3edb1a5439aa |

</details>
