# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1809 | 264 |
| LF 覆盖 | 11276 → 11243 | 1654 → 1640 |
| LF 新增 / 丢失覆盖 | 87 / 120 | 5 / 19 |
| 聚合输出 | 11276 → 11243 | 1654 → 1640 |
| 新增 / 丢失输出 | 87 / 120 | 5 / 19 |
| 预测变化样本 | 261 | 39 |
| 类别翻转 | 54 | 15 |
| 投票未变但聚合预测变化 | 23 | 9 |
| LF 冲突 | 1331 → 1003 | 197 → 139 |
| 概率变化样本 | 10249 | 1497 |
| 最大概率差的均值 | 0.021491 | 0.019893 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.11% | 82.84% |
| 全量 Macro-F1 | 81.87% | 82.51% |

验证集：修复 13 · 退化 18 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_value_disappointment | 1073 | 169 |
| lf_neg_room_hygiene_lex | 703 | 87 |
| lf_neg_lukewarm_mixed_net | 180 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 43eff015efe0e936dd44dcb3cccaf0c968041e96d484e6bfe143168924b2624a | 8f6bcd229e05370c4ed4f5dcc0b929903208ee336fb75cc6644d5366460d043e |
| results/lf_votes.csv | 7afc0ee1bbcc1f9fd6a23301eadb1e164922aecdc739e8bcd042ace207b69e7b | 9d50d6cd6a8e10b57a7b74dec561254df0a0975209e44fe7765f2e77fb359014 |
| Snorkel/weak_labels.csv | daac7efe89dcc04b8630b6d8e0aed7d59e7e6b26b8cf2653e3319166e9ffc4e7 | 7110a71d354d8f79b8046c54c92c84bd11b3f3b28c10b5adbcacf3d79bbc188d |

</details>
