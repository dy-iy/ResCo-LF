# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 4872 | 698 |
| LF 覆盖 | 11240 → 11124 | 1622 → 1624 |
| LF 新增 / 丢失覆盖 | 295 / 411 | 58 / 56 |
| 聚合输出 | 10874 → 10238 | 1570 → 1490 |
| 新增 / 丢失输出 | 485 / 1121 | 82 / 162 |
| 预测变化样本 | 1809 | 272 |
| 类别翻转 | 203 | 28 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 1248 | 82 → 186 |
| 概率变化样本 | 2045 | 313 |
| 最大概率差的均值 | 0.077706 | 0.083543 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 76.28% |
| 全量 Macro-F1 | 75.82% | 78.09% |

验证集：修复 65 · 退化 144 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 2620 | 350 |
| lf_positive_recommend_or_return | 44 | 5 |
| lf_pos_lexicon_net | 707 | 116 |
| lf_neg_value_disappointment | 1124 | 175 |
| lf_neg_service_checkin_lex | 282 | 39 |
| lf_neg_star_quality_pattern | 130 | 25 |
| lf_neg_room_hygiene_lex | 875 | 128 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 9ae544dd78e6e9ab43a5d05eccfd26f2b542cdb5ac7f300b195b471888cf0719 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | b7ee2b78f7407edd833af2e893cdcdf6c1d74a0dccedda4b0c7aafd3ca959771 |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | 58704e66c3648766113433225bb92dc38c6eaa773683e4987ffb1f9543148439 |

</details>
