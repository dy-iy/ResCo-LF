# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14427 | 2020 |
| LF 覆盖 | 35474 → 44345 | 4147 → 5489 |
| LF 新增 / 丢失覆盖 | 8871 / 0 | 1342 / 0 |
| 聚合输出 | 34261 → 42687 | 4013 → 5306 |
| 新增 / 丢失输出 | 8990 / 564 | 1356 / 63 |
| 预测变化样本 | 9556 | 1419 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 2282 | 155 → 240 |
| 概率变化样本 | 9806 | 1446 |
| 最大概率差的均值 | 0.072787 | 0.087153 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 39.67% |
| 全量 Macro-F1 | 44.33% | 54.60% |

验证集：修复 1215 · 退化 27 · 新增误标 141


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_result | 5611 | 883 |
| lf_tech_consumer_electronics | 6118 | 725 |
| lf_biz_retail_shopping | 1124 | 187 |
| lf_sports_score_pattern | 2335 | 453 |
| lf_biz_bankruptcy_distress | 860 | 118 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | 86c1045413e73fe7564f3cfdd111acab5317eaf31a1f708a7b9cda5be69ac828 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 8cdb409edc4d747909f17618c4516e382461254539c9f2863e9356f2428037d1 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | 327e05b55094b22ca2d941b351ad25f6daa10e4a37b26b861caac9cb887f4599 |

</details>
