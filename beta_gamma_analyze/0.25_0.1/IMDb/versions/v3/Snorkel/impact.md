# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5460 | 705 |
| LF 覆盖 | 10345 → 11435 | 1293 → 1434 |
| LF 新增 / 丢失覆盖 | 1090 / 0 | 141 / 0 |
| 聚合输出 | 10345 → 11435 | 1293 → 1434 |
| 新增 / 丢失输出 | 1090 / 0 | 141 / 0 |
| 预测变化样本 | 1479 | 202 |
| 类别翻转 | 389 | 61 |
| 投票未变但聚合预测变化 | 30 | 8 |
| LF 冲突 | 487 → 734 | 72 → 118 |
| 概率变化样本 | 10494 | 1298 |
| 最大概率差的均值 | 0.071088 | 0.073761 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.72% | 50.04% |
| 全量 Macro-F1 | 58.42% | 63.52% |

验证集：修复 157 · 退化 24 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_neg_confusion_cheated_balance | 2423 | 340 |
| lf_pos_underrated_defense | 877 | 114 |
| lf_neg_warning_advice | 1193 | 158 |
| lf_pos_craft_praise_balance | 822 | 100 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bead5b5183416eb63981e51fddd491a115327d4023794ff327d5709c2496505c | 14e01fa8423ef80afc9c74176507966803250069ef4be1c94d54c2cb2de8ab29 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 9719a9ace81b4a6b7d9391d6071eb3c83f2de5ecaacd5b850988fcff22ba4531 |
| Snorkel/weak_labels.csv | 7e957174c8197a778486f42a7c4ea55bd8541082020e12a12263c155779284c5 | 5a627698b800e0dac63631d9805934a0695d0926d5d19f54524805a482c4b6ff |

</details>
