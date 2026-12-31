# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 11758 | 1543 |
| LF 覆盖 | 13705 → 16378 | 1755 → 2098 |
| LF 新增 / 丢失覆盖 | 3403 / 730 | 424 / 81 |
| 聚合输出 | 13705 → 16378 | 1755 → 2098 |
| 新增 / 丢失输出 | 3403 / 730 | 424 / 81 |
| 预测变化样本 | 4500 | 550 |
| 类别翻转 | 367 | 45 |
| 投票未变但聚合预测变化 | 31 | 3 |
| LF 冲突 | 454 → 709 | 60 → 89 |
| 概率变化样本 | 15688 | 1907 |
| 最大概率差的均值 | 0.082067 | 0.077966 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.32% | 49.68% |
| 全量 Macro-F1 | 55.52% | 62.78% |

验证集：修复 386 · 退化 68 · 新增误标 83


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 2986 | 386 |
| lf_pos_short_dense_praise | 1847 | 262 |
| lf_neg_tepid_mediocrity | 1086 | 136 |
| lf_pos_positive_narrative | 6890 | 921 |
| lf_neg_price_value_complaint | 1348 | 160 |
| lf_neg_mixed_verdict_balance | 1083 | 118 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b0df523731101397fe4e996127c60ebb971b7fc544767a95397745b253262fcf | dedf7026ad9ea58769e8c5009ab14332699d125e7c30cc328fc6d1a3ec06e607 |
| results/lf_votes.csv | 08a93d08f1fabecebcc092ab06ed151b84ed8fc23705fd682b9c5d8c00d10588 | 9aa7207a437ba7180b759424185c114635dd37b1f3a612a25c2cb56684d0e3b8 |
| Snorkel/weak_labels.csv | bc03353e0948920a7d658875754adff7a8e69eaa6eacdef43362d59255eb7b32 | 213074a2ac1b63e27bbed4a560e3be200e014ec09aa1d6b057a1ff182e5aa404 |

</details>
