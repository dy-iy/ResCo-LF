# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9898 | 1289 |
| LF 覆盖 | 21454 → 21917 | 2743 → 2794 |
| LF 新增 / 丢失覆盖 | 1029 / 566 | 125 / 74 |
| 聚合输出 | 20416 → 20999 | 2606 → 2695 |
| 新增 / 丢失输出 | 1603 / 1020 | 207 / 118 |
| 预测变化样本 | 2882 | 365 |
| 类别翻转 | 259 | 40 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2832 → 2372 | 354 → 280 |
| 概率变化样本 | 3844 | 480 |
| 最大概率差的均值 | 0.050022 | 0.051084 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.95% | 64.21% |
| 全量 Macro-F1 | 69.63% | 74.46% |

验证集：修复 211 · 退化 49 · 新增误标 36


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
| simple_vote/metrics.json | 73f56a578296cb54bfee3e7b7304ce658ded15ce3e497f5498c756468d4480c8 | d2ff1a8c6a2c7f775e72bfd541cbaf61b3e716fc3191d747065eb4d671496d59 |
| results/lf_votes.csv | d1c5eaab8ff26aeb3c99af15f45cdb8e08d43a001ded209224e0a1049e1f441c | 2928cb43d2904e9c11f1253a85deb00e86ae51071cf3159907045503954bf927 |
| simple_vote/weak_labels.csv | 951938302e16ae50e1b53f6089932bc794e1501148c05d474bbf7a06aee67308 | c82d287079bb983e93e53c4705d63ca89b2815b7abae7fc709ee6edee9079752 |

</details>
