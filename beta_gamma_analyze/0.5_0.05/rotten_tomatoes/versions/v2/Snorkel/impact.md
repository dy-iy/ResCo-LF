# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2395 | 277 |
| LF 覆盖 | 717 → 2562 | 78 → 294 |
| LF 新增 / 丢失覆盖 | 1847 / 2 | 217 / 1 |
| 聚合输出 | 717 → 2562 | 78 → 294 |
| 新增 / 丢失输出 | 1847 / 2 | 217 / 1 |
| 预测变化样本 | 1884 | 222 |
| 类别翻转 | 35 | 4 |
| 投票未变但聚合预测变化 | 18 | 1 |
| LF 冲突 | 8 → 40 | 0 → 7 |
| 概率变化样本 | 2564 | 295 |
| 最大概率差的均值 | 0.119046 | 0.109230 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 21.97% |
| 全量 Macro-F1 | 10.85% | 33.29% |

验证集：修复 173 · 退化 1 · 新增误标 48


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
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | b9e5caa8f6541464c6de813850e842c8569b0333e8c54a063dbe2fc7f8e8436c |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | b376075691bfd2496c0853839870af97de32969f71656f48f89398f6afc56fdb |

</details>
