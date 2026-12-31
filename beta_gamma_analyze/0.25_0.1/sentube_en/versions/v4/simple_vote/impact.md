# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2410 | 317 |
| LF 覆盖 | 4653 → 5617 | 660 → 811 |
| LF 新增 / 丢失覆盖 | 964 / 0 | 151 / 0 |
| 聚合输出 | 4642 → 5605 | 660 → 811 |
| 新增 / 丢失输出 | 965 / 2 | 151 / 0 |
| 预测变化样本 | 967 | 151 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 47 → 49 | 2 → 2 |
| 概率变化样本 | 967 | 151 |
| 最大概率差的均值 | 0.042694 | 0.047129 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.20% | 50.62% |
| 全量 Macro-F1 | 74.50% | 79.07% |

验证集：修复 151 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_subject_reaction | 556 | 108 |
| lf_comparative_product_sentiment | 1746 | 200 |
| lf_video_production_complaint | 36 | 16 |
| lf_short_gratitude_reply | 155 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0ed719eaebec2b6f567b2abfe8a0e795967526a7e970f8f0971077d051b1a54d | a6881a6819779f18ac31922aa35dffb41b58eadfc5d05ab28ae95d41ef11c3bc |
| results/lf_votes.csv | d5e5338a5282babbbc4755a049807d6950a1634f93823c0bcbb2673948e1d75e | 5f3671655f236191c18f12b461c0b786dace659c8ad2d358efdd9df48ab8b43f |
| simple_vote/weak_labels.csv | 2673ddb6ad79b556192cbe51b528809e637ad233e897f9d1a68496f0006a22bf | 856df65195bdc89ff3341c41ffc75daa37e546a039d2b3eac9041f34b0083a3d |

</details>
