# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4251 | 543 |
| LF 覆盖 | 21917 → 22448 | 2794 → 2865 |
| LF 新增 / 丢失覆盖 | 607 / 76 | 81 / 10 |
| 聚合输出 | 21917 → 22448 | 2794 → 2865 |
| 新增 / 丢失输出 | 607 / 76 | 81 / 10 |
| 预测变化样本 | 938 | 126 |
| 类别翻转 | 255 | 35 |
| 投票未变但聚合预测变化 | 34 | 2 |
| LF 冲突 | 2372 → 2603 | 280 → 314 |
| 概率变化样本 | 12375 | 1536 |
| 最大概率差的均值 | 0.022769 | 0.023811 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.42% | 67.63% |
| 全量 Macro-F1 | 74.79% | 76.74% |

验证集：修复 93 · 退化 9 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_glow | 217 | 24 |
| lf_neg_final_verdict_lex | 124 | 14 |
| lf_neg_comparison_diminish_lex | 2161 | 288 |
| lf_neg_coupon_friction_lex | 1703 | 227 |
| lf_pos_unqualified_praise_pattern | 389 | 49 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a54579931746be3e1d7fc440bd2fb8ffe5b9507eaa8f83ead3ffc247731f882e | cfe035e5712670fe070a154311dd9a03432eb43169d36bc9b1ff61a97bd3d454 |
| results/lf_votes.csv | 2928cb43d2904e9c11f1253a85deb00e86ae51071cf3159907045503954bf927 | 648d6ecbb0ea67f71c032f7104b0e57ecc35775b85ecdf65a3605885e39cd12c |
| Snorkel/weak_labels.csv | b8f24dd9dfb62a173acac12d64267682906f1dcfedf5dfdacccbb83244cd58cd | e22b7b17cc405e7b01fbbe14dabf8e7e38f266ad2c6daede6ed20cdc8b2427a0 |

</details>
