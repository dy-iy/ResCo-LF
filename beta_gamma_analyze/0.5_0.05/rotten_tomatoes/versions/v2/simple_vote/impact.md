# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2395 | 277 |
| LF 覆盖 | 717 → 2562 | 78 → 294 |
| LF 新增 / 丢失覆盖 | 1847 / 2 | 217 / 1 |
| 聚合输出 | 709 → 2529 | 78 → 289 |
| 新增 / 丢失输出 | 1836 / 16 | 214 / 3 |
| 预测变化样本 | 1853 | 218 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 40 | 0 → 7 |
| 概率变化样本 | 1857 | 219 |
| 最大概率差的均值 | 0.108756 | 0.102817 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 21.69% |
| 全量 Macro-F1 | 10.85% | 32.99% |

验证集：修复 170 · 退化 1 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_critical_praise | 4 | 2 |
| lf_pos_lexicon_balance | 1612 | 186 |
| lf_neg_lexicon_balance | 592 | 62 |
| lf_pos_acclaim_pattern | 314 | 44 |
| lf_neg_comedy_weak | 27 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | ae6dd431e1adf01548ec18a12b34751eedfad5015c420e510595f85a5bcd6967 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | 66d05b3f8419938619299ef3e28c8d75f5d46bcba874efb1e4dbc2fcd4ac6d4e |

</details>
