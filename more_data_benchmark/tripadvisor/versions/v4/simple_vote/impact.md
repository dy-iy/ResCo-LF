# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 9784 | 1457 |
| LF 覆盖 | 10749 → 11550 | 1566 → 1690 |
| LF 新增 / 丢失覆盖 | 836 / 35 | 128 / 4 |
| 聚合输出 | 10118 → 11082 | 1476 → 1615 |
| 新增 / 丢失输出 | 1221 / 257 | 179 / 40 |
| 预测变化样本 | 1524 | 226 |
| 类别翻转 | 46 | 7 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1227 → 1631 | 164 → 234 |
| 概率变化样本 | 2224 | 329 |
| 最大概率差的均值 | 0.059644 | 0.063414 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.63% | 82.40% |
| 全量 Macro-F1 | 78.46% | 82.08% |

验证集：修复 147 · 退化 23 · 新增误标 39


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
| simple_vote/metrics.json | cf47ba0bbfe0c6b25265a20c164fc6d3a1c00d758880799a614c2d8e5c4898df | e4793fdff59ae964852977c7062db73fc83241977154d926c9e9664d5d8688bf |
| results/lf_votes.csv | b6aff0fd07d846614f2b12d443db7bdff87b6f9b896094ca215ddb24e31b522f | f1efb739bc0e8262b38ca4d3e5d323e0cf9d9b87d486f28b228d715c9b4ca64d |
| simple_vote/weak_labels.csv | 15a85e5bfcfb9a38ee545e23407e352195af0667a940da63190f74ce30b42793 | 1a00d29133592acaa1d74ce02be5682ee1fc91077c1bbda03927574589fc4205 |

</details>
