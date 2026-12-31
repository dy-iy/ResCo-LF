# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2103 | 290 |
| LF 覆盖 | 3079 → 4653 | 417 → 660 |
| LF 新增 / 丢失覆盖 | 1576 / 2 | 244 / 1 |
| 聚合输出 | 3079 → 4653 | 417 → 660 |
| 新增 / 丢失输出 | 1576 / 2 | 244 / 1 |
| 预测变化样本 | 1606 | 247 |
| 类别翻转 | 28 | 2 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 37 → 47 | 3 → 2 |
| 概率变化样本 | 3511 | 447 |
| 最大概率差的均值 | 0.004900 | 0.004906 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 40.01% |
| 全量 Macro-F1 | 35.78% | 48.49% |

验证集：修复 240 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_short_colloquial_banter | 1951 | 270 |
| lf_obfuscated_link_reward | 15 | 4 |
| lf_search_bait_money_pitch | 86 | 6 |
| lf_curious_challenge_question | 51 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | 71622404e9bf7c1ff34c8f123d65719c739c696595bbcb43a4baaf65c659023a |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | d5e5338a5282babbbc4755a049807d6950a1634f93823c0bcbb2673948e1d75e |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | b8069662f08b981964532dea9d7c2810ffcf7c68eecb50aa49fef363b597227c |

</details>
