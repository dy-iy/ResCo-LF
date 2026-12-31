# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1686 | 262 |
| LF 覆盖 | 3079 → 4376 | 417 → 631 |
| LF 新增 / 丢失覆盖 | 1298 / 1 | 214 / 0 |
| 聚合输出 | 3079 → 4376 | 417 → 631 |
| 新增 / 丢失输出 | 1298 / 1 | 214 / 0 |
| 预测变化样本 | 1321 | 219 |
| 类别翻转 | 22 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 7 | 3 → 1 |
| 概率变化样本 | 1780 | 267 |
| 最大概率差的均值 | 0.003741 | 0.005634 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 38.33% |
| 全量 Macro-F1 | 35.78% | 53.12% |

验证集：修复 212 · 退化 0 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_review_feedback | 36 | 2 |
| lf_offsite_testimonial_spam | 33 | 7 |
| lf_casual_humor_chatter | 1249 | 210 |
| lf_domain_obfuscated_gift_spam | 19 | 6 |
| lf_conversational_question | 357 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | e423f5a9c16019eb3de413a496a456d97d3a55859d34f9f405000680451d13f5 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | 811ce49c8e3ef18903f5965dda5e65da307103166c237ce98df208ac80ddf2cb |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | cbecc63a0586382fc0a888e19f1191f980fc694381e8704eca137cdb064f3e3b |

</details>
