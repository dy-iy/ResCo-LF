# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 9784 | 1457 |
| LF 覆盖 | 10749 → 11550 | 1566 → 1690 |
| LF 新增 / 丢失覆盖 | 836 / 35 | 128 / 4 |
| 聚合输出 | 10749 → 11550 | 1566 → 1690 |
| 新增 / 丢失输出 | 836 / 35 | 128 / 4 |
| 预测变化样本 | 1284 | 202 |
| 类别翻转 | 413 | 70 |
| 投票未变但聚合预测变化 | 84 | 11 |
| LF 冲突 | 1227 → 1631 | 164 → 234 |
| 概率变化样本 | 8890 | 1309 |
| 最大概率差的均值 | 0.048436 | 0.054409 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.34% | 85.85% |
| 全量 Macro-F1 | 78.44% | 82.81% |

验证集：修复 152 · 退化 33 · 新增误标 46


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 733 | 122 |
| lf_neg_amenity_hygiene_failure | 1150 | 175 |
| lf_pos_location_comfort_lex | 8189 | 1217 |
| lf_neg_booking_dispute | 551 | 82 |
| lf_neg_value_room_quality | 680 | 94 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 953ad213bee3e274e5b0270f310ccdf74dfffe9330a6af65044db96cd0313f7d | b1e5abeb42ff807d54c503d9cbc3fff04b989581b9121e4d2e49defdb200d381 |
| results/lf_votes.csv | b6aff0fd07d846614f2b12d443db7bdff87b6f9b896094ca215ddb24e31b522f | f1efb739bc0e8262b38ca4d3e5d323e0cf9d9b87d486f28b228d715c9b4ca64d |
| Snorkel/weak_labels.csv | 64bac70ef9ad71f13c4c4d44e4e3ef3d36b1748b4a89403340182a70ef81527b | b5e5ca673d5212fde23db1d47c268d428ae18160510f4db5e664f98928ce90a7 |

</details>
