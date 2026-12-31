# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1038 | 139 |
| LF 覆盖 | 10901 → 10853 | 1607 → 1602 |
| LF 新增 / 丢失覆盖 | 71 / 119 | 8 / 13 |
| 聚合输出 | 10901 → 10853 | 1607 → 1602 |
| 新增 / 丢失输出 | 71 / 119 | 8 / 13 |
| 预测变化样本 | 368 | 45 |
| 类别翻转 | 178 | 24 |
| 投票未变但聚合预测变化 | 53 | 6 |
| LF 冲突 | 972 → 734 | 122 → 89 |
| 概率变化样本 | 6273 | 953 |
| 最大概率差的均值 | 0.023138 | 0.022585 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.46% | 82.19% |
| 全量 Macro-F1 | 82.61% | 82.89% |

验证集：修复 17 · 退化 22 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance_net | 179 | 28 |
| lf_neg_expectation_failure_lex | 645 | 80 |
| lf_neg_sleep_discomfort_lex | 144 | 17 |
| lf_neg_food_dining_lex | 66 | 11 |
| lf_neg_star_mismatch | 90 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 873cdefeacedcfdabdec5a0fcf7489c876aff3b29e91453c5ef32a6b7495b8c9 | 7b4a1941d99f261cc37604114102068caa0ad3f22b142e97e1c60afdfffe8028 |
| results/lf_votes.csv | 2c28316f75b21e17940ca24d468b752ed32dd4c6053996a904d82bcd67f9140d | 286d6e4bb2cbde3b0f32f3fad5480cd8f51a2dfb01f25d3bb67d0e8380882eab |
| Snorkel/weak_labels.csv | 137a5b44bf79683b725b3d17b5015d64193ad499092d6f38ace8abc25391dfde | cc4405203786eb890e8c8b44fdd43dc06fbf4bcc4fd860eb7c6b89576ff899cf |

</details>
