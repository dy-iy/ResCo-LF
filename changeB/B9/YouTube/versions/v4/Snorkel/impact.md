# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 481 | 56 |
| LF 覆盖 | 895 → 1009 | 83 → 99 |
| LF 新增 / 丢失覆盖 | 114 / 0 | 16 / 0 |
| 聚合输出 | 895 → 1009 | 83 → 99 |
| 新增 / 丢失输出 | 114 / 0 | 16 / 0 |
| 预测变化样本 | 132 | 17 |
| 类别翻转 | 18 | 1 |
| 投票未变但聚合预测变化 | 0 | 1 |
| LF 冲突 | 4 → 25 | 4 → 4 |
| 概率变化样本 | 794 | 85 |
| 最大概率差的均值 | 0.037691 | 0.078324 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.33% | 79.17% |
| 全量 Macro-F1 | 80.69% | 86.53% |

验证集：修复 14 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_music_reaction_ham | 154 | 30 |
| lf_search_channel_redirect_spam | 202 | 13 |
| lf_like_subscribe_bait_spam | 68 | 3 |
| lf_reflective_music_lexicon_ham | 33 | 8 |
| lf_money_link_redirect_spam | 63 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389a49d952f5d020cd1ddaf2285c14b2413090567c1534b98f7fa18a72bea63e | 137eeb815764ff50d328595f6616cdd14cad7a3906baa10743940e1aedd80499 |
| results/lf_votes.csv | 3e1b672377f54ee71486314133f9b71c533671c276917b995dba1fd1514de965 | 6cd9e808d97f1277bab9e575cee242cd2f068d062271fdcec542f885f89db6a0 |
| Snorkel/weak_labels.csv | bb1107351e8a6e97658a76186bcdc39f64943af639b57246a3e4305bf2b9aeb8 | 4be40512bd06b83c28cb3512e63cec3536c1dd5a47043263069dccdff17465d3 |

</details>
