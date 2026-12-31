# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9898 | 1289 |
| LF 覆盖 | 21454 → 21917 | 2743 → 2794 |
| LF 新增 / 丢失覆盖 | 1029 / 566 | 125 / 74 |
| 聚合输出 | 21454 → 21917 | 2743 → 2794 |
| 新增 / 丢失输出 | 1029 / 566 | 125 / 74 |
| 预测变化样本 | 3004 | 380 |
| 类别翻转 | 1409 | 181 |
| 投票未变但聚合预测变化 | 222 | 29 |
| LF 冲突 | 2832 → 2372 | 354 → 280 |
| 概率变化样本 | 15985 | 1991 |
| 最大概率差的均值 | 0.080255 | 0.082232 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.05% | 65.42% |
| 全量 Macro-F1 | 68.11% | 74.79% |

验证集：修复 258 · 退化 54 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 834 | 117 |
| lf_pos_tail_glow | 2194 | 282 |
| lf_neg_final_verdict_lex | 4062 | 478 |
| lf_neg_escalation_complaint_lex | 1538 | 198 |
| lf_pos_food_service_value_lex | 3107 | 452 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8a58a66ba83d283fdbf22b1404702e03482e78f799c3f78eff4df11fd872b6a7 | a54579931746be3e1d7fc440bd2fb8ffe5b9507eaa8f83ead3ffc247731f882e |
| results/lf_votes.csv | d1c5eaab8ff26aeb3c99af15f45cdb8e08d43a001ded209224e0a1049e1f441c | 2928cb43d2904e9c11f1253a85deb00e86ae51071cf3159907045503954bf927 |
| Snorkel/weak_labels.csv | ecea9991437ca6e99bcc0b904ce707fa239d5eaa332ba9a9fa790fc3d51a4541 | b8f24dd9dfb62a173acac12d64267682906f1dcfedf5dfdacccbb83244cd58cd |

</details>
