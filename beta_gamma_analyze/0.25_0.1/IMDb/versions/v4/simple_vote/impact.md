# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8406 | 1018 |
| LF 覆盖 | 11435 → 13028 | 1434 → 1621 |
| LF 新增 / 丢失覆盖 | 1612 / 19 | 189 / 2 |
| 聚合输出 | 11075 → 12651 | 1378 → 1567 |
| 新增 / 丢失输出 | 1748 / 172 | 211 / 22 |
| 预测变化样本 | 1925 | 234 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 734 → 880 | 118 → 130 |
| 概率变化样本 | 2122 | 262 |
| 最大概率差的均值 | 0.046508 | 0.044398 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.56% | 54.60% |
| 全量 Macro-F1 | 62.40% | 66.77% |

验证集：修复 165 · 退化 14 · 新增误标 47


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
| simple_vote/metrics.json | 04504d177cce1d895f85dc3ef9c0c6ed9f48c81b742fda2a4b7a5081ad3a043c | 36f3f7bf21d1d7d7b120697f1c2e1f83218b35a1960bc5e0530a8efb725ec8d5 |
| results/lf_votes.csv | 9719a9ace81b4a6b7d9391d6071eb3c83f2de5ecaacd5b850988fcff22ba4531 | a229f2cc01fc3e7ab7d87a0be1b3a4ce5d6515b1a45d47527c70d384da08741c |
| simple_vote/weak_labels.csv | c567c7ab498ab8b3dfc28ff1a9c5cbe0f5bbb71048cf9a5e0bcb608b1557d4b2 | 2906b06c28c2d362076995025cb4d780735cfafe587b604600ec05457bfad8f3 |

</details>
