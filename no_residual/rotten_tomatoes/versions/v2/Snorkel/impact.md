# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2432 | 309 |
| LF 覆盖 | 717 → 2513 | 78 → 316 |
| LF 新增 / 丢失覆盖 | 1809 / 13 | 241 / 3 |
| 聚合输出 | 717 → 2513 | 78 → 316 |
| 新增 / 丢失输出 | 1809 / 13 | 241 / 3 |
| 预测变化样本 | 1851 | 248 |
| 类别翻转 | 29 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 68 | 0 → 8 |
| 概率变化样本 | 2526 | 319 |
| 最大概率差的均值 | 0.124081 | 0.125469 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 24.04% |
| 全量 Macro-F1 | 10.85% | 36.94% |

验证集：修复 195 · 退化 1 · 新增误标 50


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
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | 868c184674bb05bffefbab1f9fb44ddc700f1fa1be0ca82f9a2f7b3951e6f67e |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 2064ea68ac23c0281e019992b8c92e0bedcf7acb2a6a27b1f881a61160a2a1f0 |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | d140a8f3d835ae570cda839eca1068bd3ef54514bb1e78aac533b4ff4bf405a5 |

</details>
