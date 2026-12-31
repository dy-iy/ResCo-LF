# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2652 | 344 |
| LF 覆盖 | 717 → 2710 | 78 → 347 |
| LF 新增 / 丢失覆盖 | 1994 / 1 | 271 / 2 |
| 聚合输出 | 717 → 2710 | 78 → 347 |
| 新增 / 丢失输出 | 1994 / 1 | 271 / 2 |
| 预测变化样本 | 2000 | 274 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 35 | 0 → 4 |
| 概率变化样本 | 2711 | 349 |
| 最大概率差的均值 | 0.118531 | 0.121717 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 25.73% |
| 全量 Macro-F1 | 10.85% | 37.82% |

验证集：修复 212 · 退化 0 · 新增误标 60


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 34 | 4 |
| lf_positive_lexicon_balance | 1910 | 247 |
| lf_negative_lexicon_balance | 693 | 83 |
| lf_negative_too_more_contrast | 50 | 9 |
| lf_negative_execution_failure | 109 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | 71022a98654518eae4a8d6d7a047f5d39d3d35f216d684ec104e4f6955e88167 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | a7a0df3c4571345b11db5b68823ba42987f38172e715ca64464b62c67319a2aa |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | ec540bca83106f9aeea269066cb3bdfbcdda735d523656ff8bec8fc4e4d8f88f |

</details>
