# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5639 | 648 |
| LF 覆盖 | 52702 → 54082 | 6600 → 6787 |
| LF 新增 / 丢失覆盖 | 1380 / 0 | 187 / 0 |
| 聚合输出 | 52702 → 54082 | 6600 → 6787 |
| 新增 / 丢失输出 | 1380 / 0 | 187 / 0 |
| 预测变化样本 | 1643 | 223 |
| 类别翻转 | 263 | 36 |
| 投票未变但聚合预测变化 | 67 | 4 |
| LF 冲突 | 2576 → 2853 | 312 → 343 |
| 概率变化样本 | 44763 | 5592 |
| 最大概率差的均值 | 0.018464 | 0.019657 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.37% | 50.61% |
| 全量 Macro-F1 | 63.03% | 64.04% |

验证集：修复 165 · 退化 16 · 新增误标 53


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy_rights | 1480 | 244 |
| lf_tech_consumer_electronics | 1505 | 212 |
| lf_business_quarterly_results | 2388 | 165 |
| lf_business_mortgage_housing | 181 | 28 |
| lf_business_labor_employment | 172 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 42247af8a667fe9cd7338749be60c2bec66b3f476bab63c10734474e03d8b81d | 31106a9cf071b04a638fcb24d1a2ded33412e569b794a707e019500215d9ca05 |
| results/lf_votes.csv | 05768705873f01ecf3f094c14440e1db262383951dc0a1082347a788d73c2a00 | b5436783e8104138170468055fef4dbbd79040d85867abdcc7641c82a07c6c5e |
| Snorkel/weak_labels.csv | cf05c9cb9eb3a7ee9277e445946fea3ebffef4bddaab5da3ab36d6329ca3fc01 | 25c309967c78d57032b2e20687c0368696cb7a5702d1ca1fbf67243dc86c4ffe |

</details>
