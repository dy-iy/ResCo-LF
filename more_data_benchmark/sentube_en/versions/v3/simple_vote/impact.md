# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2016 | 287 |
| LF 覆盖 | 3079 → 4467 | 417 → 638 |
| LF 新增 / 丢失覆盖 | 1388 / 0 | 221 / 0 |
| 聚合输出 | 3077 → 4455 | 415 → 636 |
| 新增 / 丢失输出 | 1387 / 9 | 222 / 1 |
| 预测变化样本 | 1396 | 223 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 55 | 3 → 5 |
| 概率变化样本 | 1435 | 224 |
| 最大概率差的均值 | 0.062112 | 0.069320 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 39.58% |
| 全量 Macro-F1 | 57.80% | 72.14% |

验证集：修复 221 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_domain_spam | 151 | 10 |
| lf_casual_laughter_chat | 1423 | 225 |
| lf_search_bait_spam | 110 | 12 |
| lf_conversational_question_reply | 212 | 39 |
| lf_price_value_quip | 232 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | 12012fc7a7fe2122534ef13a5c94a69f8ed89a01bfb8ad8424479139a0dba571 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | c1558dd1e6000bb0693d24590b368d7ff91c5d4bbac7b0753d9365655bd0f732 |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | 413b45b9bc71d5655a3083b6516b1f5c9c1abe54e2bc1416fa3edf0e70e980c7 |

</details>
