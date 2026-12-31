# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 362 | 135 |
| LF 覆盖 | 556 → 588 | 183 → 206 |
| LF 新增 / 丢失覆盖 | 56 / 24 | 24 / 1 |
| 聚合输出 | 556 → 588 | 183 → 206 |
| 新增 / 丢失输出 | 56 / 24 | 24 / 1 |
| 预测变化样本 | 82 | 25 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 4 | 2 → 2 |
| 概率变化样本 | 410 | 139 |
| 最大概率差的均值 | 0.032649 | 0.046834 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 65.91% |
| 全量 Macro-F1 | 73.46% | 79.45% |

验证集：修复 24 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_investment_hype_opportunity | 71 | 44 |
| lf_opinion_analysis_thread_safe | 47 | 19 |
| lf_help_seek_third_party_recommendation | 234 | 84 |
| lf_argument_critique_no_promo | 18 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 6a2ed65002fa3cb8d4ddddac5d70240fffbeb451b47c986f1010384b49e9c855 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 042ea4a382eaf8d3d65e5f4365a90190042cf2d24963d3dc4f245a13ed60173e |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | ef2adaab13dae683e09b00edca4daca150b7142f9599b893a3a8fbbf54248a0d |

</details>
