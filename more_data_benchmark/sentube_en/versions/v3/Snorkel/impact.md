# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2016 | 287 |
| LF 覆盖 | 3079 → 4467 | 417 → 638 |
| LF 新增 / 丢失覆盖 | 1388 / 0 | 221 / 0 |
| 聚合输出 | 3079 → 4467 | 417 → 638 |
| 新增 / 丢失输出 | 1388 / 0 | 221 / 0 |
| 预测变化样本 | 1437 | 225 |
| 类别翻转 | 49 | 4 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 37 → 55 | 3 → 5 |
| 概率变化样本 | 1881 | 282 |
| 最大概率差的均值 | 0.006359 | 0.005987 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 38.83% |
| 全量 Macro-F1 | 35.78% | 53.39% |

验证集：修复 220 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_domain_spam | 151 | 10 |
| lf_casual_laughter_chat | 1423 | 225 |
| lf_search_bait_spam | 110 | 12 |
| lf_conversational_question_reply | 212 | 39 |
| lf_price_value_quip | 232 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | 960dd25c8ba63ab6cbc89d3fe8e89f6ad6f00706cc199e7a7d79e6a9c49b415d |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | c1558dd1e6000bb0693d24590b368d7ff91c5d4bbac7b0753d9365655bd0f732 |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | 76ef18cfa270179ca4ab21df14375031d6ef632cc247d088f84f9b17ecdfe2a0 |

</details>
