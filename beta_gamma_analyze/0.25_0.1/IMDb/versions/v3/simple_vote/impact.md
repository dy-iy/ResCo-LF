# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5460 | 705 |
| LF 覆盖 | 10345 → 11435 | 1293 → 1434 |
| LF 新增 / 丢失覆盖 | 1090 / 0 | 141 / 0 |
| 聚合输出 | 10066 → 11075 | 1251 → 1378 |
| 新增 / 丢失输出 | 1213 / 204 | 162 / 35 |
| 预测变化样本 | 1441 | 200 |
| 类别翻转 | 24 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 734 | 72 → 118 |
| 概率变化样本 | 1622 | 231 |
| 最大概率差的均值 | 0.034647 | 0.038306 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 48.56% |
| 全量 Macro-F1 | 57.56% | 62.40% |

验证集：修复 138 · 退化 15 · 新增误标 27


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
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 04504d177cce1d895f85dc3ef9c0c6ed9f48c81b742fda2a4b7a5081ad3a043c |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 9719a9ace81b4a6b7d9391d6071eb3c83f2de5ecaacd5b850988fcff22ba4531 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | c567c7ab498ab8b3dfc28ff1a9c5cbe0f5bbb71048cf9a5e0bcb608b1557d4b2 |

</details>
