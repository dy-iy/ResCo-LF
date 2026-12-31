# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2696 | 383 |
| LF 覆盖 | 3079 → 4759 | 417 → 675 |
| LF 新增 / 丢失覆盖 | 1680 / 0 | 258 / 0 |
| 聚合输出 | 3077 → 4752 | 415 → 674 |
| 新增 / 丢失输出 | 1680 / 5 | 259 / 0 |
| 预测变化样本 | 1685 | 259 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 42 | 3 → 3 |
| 概率变化样本 | 1716 | 260 |
| 最大概率差的均值 | 0.074627 | 0.080680 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 41.95% |
| 全量 Macro-F1 | 57.80% | 72.27% |

验证集：修复 258 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_link_spam | 15 | 3 |
| lf_short_question_dialogue | 1347 | 206 |
| lf_search_solicitation_spam | 115 | 7 |
| lf_casual_conversation_markers | 796 | 107 |
| lf_casual_critique_lexicon | 542 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | 2924dc0b80d636c0e353eed693acd7e44d028c8f2528c6e7101d2f9bc81dbd7a |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | 43e6c33f14fdee1fa1c5d38d759bd4ad47b00252498c2eabaf564479e6d314f5 |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | 9a8ac4122f79a6a04eaeb0f952018280536b8197e0c112faacfa5effe519e726 |

</details>
