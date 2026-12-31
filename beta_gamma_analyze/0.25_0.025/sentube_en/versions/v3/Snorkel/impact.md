# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2696 | 383 |
| LF 覆盖 | 3079 → 4759 | 417 → 675 |
| LF 新增 / 丢失覆盖 | 1680 / 0 | 258 / 0 |
| 聚合输出 | 3079 → 4759 | 417 → 675 |
| 新增 / 丢失输出 | 1680 / 0 | 258 / 0 |
| 预测变化样本 | 1709 | 260 |
| 类别翻转 | 29 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 37 → 42 | 3 → 3 |
| 概率变化样本 | 2264 | 332 |
| 最大概率差的均值 | 0.005233 | 0.004468 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 41.01% |
| 全量 Macro-F1 | 35.78% | 49.01% |

验证集：修复 255 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_link_spam | 15 | 3 |
| lf_short_question_dialogue | 1347 | 206 |
| lf_search_solicitation_spam | 115 | 7 |
| lf_casual_conversation_markers | 796 | 107 |
| lf_casual_critique_lexicon | 542 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | cd5f43eca62e45352a0cf96c2ca8b7831872c05e104e5d9c1ac17e16bb4abdd7 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | 43e6c33f14fdee1fa1c5d38d759bd4ad47b00252498c2eabaf564479e6d314f5 |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | 0c6de249c355ec0d330939a302790d805908c01afe85420f354c56f1a9397a6c |

</details>
