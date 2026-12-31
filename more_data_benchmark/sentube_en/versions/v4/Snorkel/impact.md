# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2476 | 338 |
| LF 覆盖 | 4467 → 5590 | 638 → 796 |
| LF 新增 / 丢失覆盖 | 1128 / 5 | 159 / 1 |
| 聚合输出 | 4467 → 5590 | 638 → 796 |
| 新增 / 丢失输出 | 1128 / 5 | 159 / 1 |
| 预测变化样本 | 1138 | 162 |
| 类别翻转 | 5 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 55 → 44 | 5 → 4 |
| 概率变化样本 | 2992 | 439 |
| 最大概率差的均值 | 0.002658 | 0.003133 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.83% | 48.56% |
| 全量 Macro-F1 | 53.39% | 54.58% |

验证集：修复 159 · 退化 3 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_bait_spam | 32 | 5 |
| lf_casual_signal_multiple | 1162 | 179 |
| lf_desire_short_comment | 1016 | 137 |
| lf_short_product_question | 547 | 74 |
| lf_choice_comparison_question | 351 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 960dd25c8ba63ab6cbc89d3fe8e89f6ad6f00706cc199e7a7d79e6a9c49b415d | c9f7d587e1899f5aa1fdb4592e4da02983419e7f4097183bbf2c844eb4d548cf |
| results/lf_votes.csv | c1558dd1e6000bb0693d24590b368d7ff91c5d4bbac7b0753d9365655bd0f732 | 5196421021487a74824980c778067f5041f074c03dd7baadd1f284cef848b7bb |
| Snorkel/weak_labels.csv | 76ef18cfa270179ca4ab21df14375031d6ef632cc247d088f84f9b17ecdfe2a0 | e0bf2157802e8ca4eac4d25c07a452134d8985bb3dad7dfbe0476444f7574935 |

</details>
