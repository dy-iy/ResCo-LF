# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1686 | 262 |
| LF 覆盖 | 3079 → 4376 | 417 → 631 |
| LF 新增 / 丢失覆盖 | 1298 / 1 | 214 / 0 |
| 聚合输出 | 3077 → 4370 | 415 → 630 |
| 新增 / 丢失输出 | 1299 / 6 | 215 / 0 |
| 预测变化样本 | 1305 | 215 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 7 | 3 → 1 |
| 概率变化样本 | 1339 | 216 |
| 最大概率差的均值 | 0.058526 | 0.067312 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 39.20% |
| 全量 Macro-F1 | 57.80% | 72.67% |

验证集：修复 214 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_review_feedback | 36 | 2 |
| lf_offsite_testimonial_spam | 33 | 7 |
| lf_casual_humor_chatter | 1249 | 210 |
| lf_domain_obfuscated_gift_spam | 19 | 6 |
| lf_conversational_question | 357 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | b9efd9e007b07d7b1ccb9f01f6f3b0cbf84268199a4986186ec64763eb994326 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | 811ce49c8e3ef18903f5965dda5e65da307103166c237ce98df208ac80ddf2cb |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | f5969f4517db5e0d8982b7eb6154602a2ef0b5894d56de64bbc9b66b109d6f95 |

</details>
