# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 362 | 135 |
| LF 覆盖 | 556 → 588 | 183 → 206 |
| LF 新增 / 丢失覆盖 | 56 / 24 | 24 / 1 |
| 聚合输出 | 554 → 585 | 182 → 206 |
| 新增 / 丢失输出 | 56 / 25 | 25 / 1 |
| 预测变化样本 | 82 | 26 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 4 | 2 → 2 |
| 概率变化样本 | 83 | 27 |
| 最大概率差的均值 | 0.033068 | 0.041396 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 65.91% |
| 全量 Macro-F1 | 73.21% | 79.45% |

验证集：修复 25 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | de4d4a1f9ce804292b202423ce50cd14508541dc856784aca7cd1d1519bb77c2 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 042ea4a382eaf8d3d65e5f4365a90190042cf2d24963d3dc4f245a13ed60173e |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 1df002c7faea2702649a692485da03862160ed634b092132b167556d3e3eeb4e |

</details>
