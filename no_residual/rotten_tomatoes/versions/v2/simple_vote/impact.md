# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2432 | 309 |
| LF 覆盖 | 717 → 2513 | 78 → 316 |
| LF 新增 / 丢失覆盖 | 1809 / 13 | 241 / 3 |
| 聚合输出 | 709 → 2459 | 78 → 308 |
| 新增 / 丢失输出 | 1790 / 40 | 238 / 8 |
| 预测变化样本 | 1832 | 247 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 68 | 0 → 8 |
| 概率变化样本 | 1837 | 247 |
| 最大概率差的均值 | 0.107387 | 0.116432 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 23.76% |
| 全量 Macro-F1 | 10.85% | 36.70% |

验证集：修复 193 · 退化 2 · 新增误标 46


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 16 | 4 |
| lf_pos_lexicon_balance | 1376 | 167 |
| lf_neg_lexicon_balance | 871 | 106 |
| lf_neg_negation_deflation | 207 | 35 |
| lf_pos_pattern_endorsement | 84 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | 80a77ca018cb4b4e70bca59fac1f8f46599012328cf5f9d372a7a70af3996c09 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 2064ea68ac23c0281e019992b8c92e0bedcf7acb2a6a27b1f881a61160a2a1f0 |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | 886a47dfa6f81a185613e1648e8839f867f02351f4315e70ffeb453abbcc5e3c |

</details>
