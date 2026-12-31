# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 11758 | 1543 |
| LF 覆盖 | 13705 → 16378 | 1755 → 2098 |
| LF 新增 / 丢失覆盖 | 3403 / 730 | 424 / 81 |
| 聚合输出 | 13393 → 15986 | 1720 → 2046 |
| 新增 / 丢失输出 | 3515 / 922 | 434 / 108 |
| 预测变化样本 | 4533 | 555 |
| 类别翻转 | 96 | 13 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 454 → 709 | 60 → 89 |
| 概率变化样本 | 4701 | 579 |
| 最大概率差的均值 | 0.076316 | 0.075145 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.95% | 49.53% |
| 全量 Macro-F1 | 55.30% | 63.29% |

验证集：修复 389 · 退化 63 · 新增误标 58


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
| simple_vote/metrics.json | 90a088cfcb2f0dc2f7aaa498e2789192ea62b2406288f4d527d02bb43f343f74 | 2ac26a0c67cc5b4815c0b6ea7fc86d7d1257dcc5f93e7e503e4fa0bb92a712c7 |
| results/lf_votes.csv | 08a93d08f1fabecebcc092ab06ed151b84ed8fc23705fd682b9c5d8c00d10588 | 9aa7207a437ba7180b759424185c114635dd37b1f3a612a25c2cb56684d0e3b8 |
| simple_vote/weak_labels.csv | 7d8e747de46e76085c9d65849cc39d200e23393cf0d941dc470bc1f88aba4889 | 4144e8401076262f21bf0136b252114e0fd78a32dcbd8338aac316ef7f14e916 |

</details>
