# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1938 | 288 |
| LF 覆盖 | 10927 → 10973 | 1587 → 1594 |
| LF 新增 / 丢失覆盖 | 179 / 133 | 31 / 24 |
| 聚合输出 | 10927 → 10973 | 1587 → 1594 |
| 新增 / 丢失输出 | 179 / 133 | 31 / 24 |
| 预测变化样本 | 433 | 74 |
| 类别翻转 | 121 | 19 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 957 → 1150 | 150 → 164 |
| 概率变化样本 | 7841 | 1151 |
| 最大概率差的均值 | 0.026067 | 0.026901 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.31% | 80.55% |
| 全量 Macro-F1 | 82.25% | 81.54% |

验证集：修复 19 · 退化 33 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 299 | 48 |
| lf_neg_staff_attitude_lex | 129 | 26 |
| lf_neg_theft_pattern | 46 | 8 |
| lf_neg_booking_dispute_struct | 615 | 90 |
| lf_neg_room_value_ledger | 1117 | 155 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7ce988172a2a5aaa866e794d8cadf6365f6142537b4f81ec6a554235efead3b6 | ebbea8705a1e0e6eb85eb0e00b10d5e4e9e24cc713140e28495e98f0dcd178d7 |
| results/lf_votes.csv | 40935d0e026d9954001b9153a1dfae4f8477796ebaa5f68de702edb85ccbeb01 | ebdc5c2044bc651fa2a08ad690ea3a30b6f97be851a62188895a60acbf1406dc |
| Snorkel/weak_labels.csv | 4bf5081c62c1793704c4664ffac950b2478bfb61d53eadc4243445326670540c | fd0dcb9eeba77f53f36b7616dc4ce55e2e4a85c313c714e96fa300fa4dabcd3a |

</details>
