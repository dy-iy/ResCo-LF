# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 481 | 56 |
| LF 覆盖 | 895 → 1009 | 83 → 99 |
| LF 新增 / 丢失覆盖 | 114 / 0 | 16 / 0 |
| 聚合输出 | 894 → 991 | 82 → 98 |
| 新增 / 丢失输出 | 115 / 18 | 16 / 0 |
| 预测变化样本 | 133 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 25 | 4 → 4 |
| 概率变化样本 | 138 | 16 |
| 最大概率差的均值 | 0.039927 | 0.066667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 80.83% |
| 全量 Macro-F1 | 80.04% | 88.81% |

验证集：修复 16 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 1e1834ba1e178a70443f5b578545aa8d26ae328202de7c98b6293c144aee2cc2 | bb805f660a9fac5aa1012370e224a62825eb76569f17bda1b472ad55467dcd67 |
| results/lf_votes.csv | 3e1b672377f54ee71486314133f9b71c533671c276917b995dba1fd1514de965 | 6cd9e808d97f1277bab9e575cee242cd2f068d062271fdcec542f885f89db6a0 |
| simple_vote/weak_labels.csv | f56fb69ffbae5bdf644bf4fd5a8e9459de5f95cf6c31e9b9ae7f0e00a2ad44ec | 8c6d711b8c0ef7a64db0d45fc467c9656c90f96881df46df23c18c370fa2ea53 |

</details>
