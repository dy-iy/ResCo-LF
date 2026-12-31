# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2410 | 317 |
| LF 覆盖 | 4653 → 5617 | 660 → 811 |
| LF 新增 / 丢失覆盖 | 964 / 0 | 151 / 0 |
| 聚合输出 | 4653 → 5617 | 660 → 811 |
| 新增 / 丢失输出 | 964 / 0 | 151 / 0 |
| 预测变化样本 | 965 | 151 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 47 → 49 | 2 → 2 |
| 概率变化样本 | 4536 | 620 |
| 最大概率差的均值 | 0.002132 | 0.002219 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.01% | 49.44% |
| 全量 Macro-F1 | 48.49% | 53.04% |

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
| Snorkel/metrics.json | 71622404e9bf7c1ff34c8f123d65719c739c696595bbcb43a4baaf65c659023a | 17e7ae4fbfad749ba0942ac0d4f935b43e4143f75cb9b7de9f6298bed8aaa596 |
| results/lf_votes.csv | d5e5338a5282babbbc4755a049807d6950a1634f93823c0bcbb2673948e1d75e | 5f3671655f236191c18f12b461c0b786dace659c8ad2d358efdd9df48ab8b43f |
| Snorkel/weak_labels.csv | b8069662f08b981964532dea9d7c2810ffcf7c68eecb50aa49fef363b597227c | b0941ed88c877582e04a50236347adc154cae7c3dee8b73cdbb2c7e95bb0baa6 |

</details>
