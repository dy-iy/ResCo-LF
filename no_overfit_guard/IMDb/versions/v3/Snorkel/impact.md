# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10172 | 1243 |
| LF 覆盖 | 7580 → 13543 | 970 → 1670 |
| LF 新增 / 丢失覆盖 | 5963 / 0 | 700 / 0 |
| 聚合输出 | 7580 → 13543 | 970 → 1670 |
| 新增 / 丢失输出 | 5963 / 0 | 700 / 0 |
| 预测变化样本 | 6336 | 746 |
| 类别翻转 | 373 | 46 |
| 投票未变但聚合预测变化 | 74 | 7 |
| LF 冲突 | 332 → 727 | 52 → 101 |
| 概率变化样本 | 12161 | 1515 |
| 最大概率差的均值 | 0.170500 | 0.161432 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.56% | 55.20% |
| 全量 Macro-F1 | 49.80% | 64.44% |

验证集：修复 548 · 退化 32 · 新增误标 198


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_turnaround_net | 8023 | 963 |
| lf_pos_craft_emotion_lex | 5479 | 657 |
| lf_neg_disappoint_drag_lex | 971 | 123 |
| lf_neg_incoherent_mess_lex | 178 | 29 |
| lf_pos_critics_reversal | 589 | 78 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c4e38aad4c45661a694a2646126bf8288890f3ecdbfa3a2f4d67784293b86faa | d73ec7a9c9f913753c0000593ba55ef34966317cbc5c1bbd449b641b157d6653 |
| results/lf_votes.csv | 5eec199997233a45c97fbeee6ce5c9e6e60241fbfd1449950f158e7ad0143475 | 10058d7c8bc58d49d3ec0b4a22fe0db3cbbe3f4077cec996cac87376bc38c5fa |
| Snorkel/weak_labels.csv | e057056dc9c1d6f000a9e83d311f09a8a2836e8ebdceba051f17d0647cf2f35b | d4d71c1a21f92dad94977776e69cc63c5df63e3c9c4c928dbf8c84a5cd0b1f00 |

</details>
