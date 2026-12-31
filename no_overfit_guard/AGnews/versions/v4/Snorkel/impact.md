# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17475 | 1865 |
| LF 覆盖 | 48156 → 54479 | 5876 → 6668 |
| LF 新增 / 丢失覆盖 | 6323 / 0 | 792 / 0 |
| 聚合输出 | 48156 → 54479 | 5876 → 6668 |
| 新增 / 丢失输出 | 6323 / 0 | 792 / 0 |
| 预测变化样本 | 9977 | 1121 |
| 类别翻转 | 3654 | 329 |
| 投票未变但聚合预测变化 | 2235 | 224 |
| LF 冲突 | 2106 → 3383 | 220 → 330 |
| 概率变化样本 | 54479 | 6668 |
| 最大概率差的均值 | 0.093146 | 0.086308 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.56% | 48.79% |
| 全量 Macro-F1 | 59.35% | 62.60% |

验证集：修复 736 · 退化 228 · 新增误标 355


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_lex_net | 14079 | 1448 |
| lf_world_casualty_official | 1705 | 188 |
| lf_tech_copyright_file | 656 | 122 |
| lf_biz_fin_distress | 847 | 92 |
| lf_biz_macro_indicator | 1821 | 224 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6a0d53890d9cb83d7e62f18cf93985ff3547269d96310aafdbeba1f196aea50f | b788ff280e3486a983970d72c83ec5ad454283422dbeb9447de77441c89d6894 |
| results/lf_votes.csv | c153ae047a5a23f0ada225104493fecc6b4c3bbbee7061877121e5312f83223a | a16be0f29f18fbde83dfaea1dff7c98f85c466f29f3da2c11083bb95f78e3143 |
| Snorkel/weak_labels.csv | 93f9af241a814ebace027f3636bef99fe0e176903fa31b452c9605829297e20c | a33ea45fc30bce9bebbdf24dd79ddf9930d0612a54d48569a32f9df5952ed6be |

</details>
