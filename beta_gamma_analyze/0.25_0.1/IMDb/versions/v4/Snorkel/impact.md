# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8406 | 1018 |
| LF 覆盖 | 11435 → 13028 | 1434 → 1621 |
| LF 新增 / 丢失覆盖 | 1612 / 19 | 189 / 2 |
| 聚合输出 | 11435 → 13028 | 1434 → 1621 |
| 新增 / 丢失输出 | 1612 / 19 | 189 / 2 |
| 预测变化样本 | 1854 | 215 |
| 类别翻转 | 223 | 24 |
| 投票未变但聚合预测变化 | 38 | 4 |
| LF 冲突 | 734 → 880 | 118 → 130 |
| 概率变化样本 | 10222 | 1248 |
| 最大概率差的均值 | 0.092989 | 0.088607 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.04% | 55.80% |
| 全量 Macro-F1 | 63.52% | 67.51% |

验证集：修复 161 · 退化 17 · 新增误标 52


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_confusion_cheated_balance | 167 | 31 |
| lf_pos_underrated_defense | 70 | 12 |
| lf_pos_tail_lexicon_balance | 5741 | 662 |
| lf_neg_tail_lexicon_balance | 2151 | 282 |
| lf_neg_dull_pacing_balance | 819 | 103 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 14e01fa8423ef80afc9c74176507966803250069ef4be1c94d54c2cb2de8ab29 | 0bbd4ef50b206b84f154d26c4476a9075c754389cb2e5ba16002fededc17043f |
| results/lf_votes.csv | 9719a9ace81b4a6b7d9391d6071eb3c83f2de5ecaacd5b850988fcff22ba4531 | a229f2cc01fc3e7ab7d87a0be1b3a4ce5d6515b1a45d47527c70d384da08741c |
| Snorkel/weak_labels.csv | 5a627698b800e0dac63631d9805934a0695d0926d5d19f54524805a482c4b6ff | d9c4252f36c7a3667488ef173c3d35c694077919589b2e27f51a531d4360593c |

</details>
