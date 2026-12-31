# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 9686 | 1443 |
| LF 覆盖 | 10901 → 11775 | 1584 → 1711 |
| LF 新增 / 丢失覆盖 | 874 / 0 | 127 / 0 |
| 聚合输出 | 10901 → 11775 | 1584 → 1711 |
| 新增 / 丢失输出 | 874 / 0 | 127 / 0 |
| 预测变化样本 | 1173 | 172 |
| 类别翻转 | 299 | 45 |
| 投票未变但聚合预测变化 | 36 | 4 |
| LF 冲突 | 1324 → 1620 | 175 → 222 |
| 概率变化样本 | 9237 | 1354 |
| 最大概率差的均值 | 0.045450 | 0.046066 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.22% | 86.94% |
| 全量 Macro-F1 | 79.91% | 82.47% |

验证集：修复 140 · 退化 17 · 新增误标 32


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_discourse_balance | 8776 | 1298 |
| lf_neg_discourse_balance | 643 | 102 |
| lf_pos_verdict_phrases | 676 | 103 |
| lf_neg_verdict_phrases | 289 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 29dd528380442aa3b8cf25e1ba3a1d7bebe37bdff43591a3cad904a4f8c63d9c | 16ddc2cd90cff3b71a2f92fd3f620f6aba13c4952328f15715443ff9e2b9d9c4 |
| results/lf_votes.csv | b4ea33aedefa700fbdd97aa813ab5be348586a376480a748ac6b97279f4c4dce | aa33f89e9c25ed56bef98b6b3b565caa456764a2e6af546066cb006950c2b459 |
| Snorkel/weak_labels.csv | 9c377211530143467e2438f1446f41e22f0571675b265b96751d520b951b4a7b | 85e7ab13282be206fffd3defaa9cbf09a3575ab2af1369899fbe7d79539b83c3 |

</details>
