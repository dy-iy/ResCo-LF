# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1178 | 157 |
| LF 覆盖 | 2562 → 3028 | 294 → 367 |
| LF 新增 / 丢失覆盖 | 466 / 0 | 73 / 0 |
| 聚合输出 | 2562 → 3028 | 294 → 367 |
| 新增 / 丢失输出 | 466 / 0 | 73 / 0 |
| 预测变化样本 | 505 | 76 |
| 类别翻转 | 39 | 3 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 40 → 102 | 7 → 12 |
| 概率变化样本 | 2847 | 347 |
| 最大概率差的均值 | 0.042210 | 0.048129 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.97% | 27.98% |
| 全量 Macro-F1 | 33.29% | 40.42% |

验证集：修复 66 · 退化 2 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_artful_balance | 680 | 95 |
| lf_neg_hedged_diminish | 191 | 28 |
| lf_neg_tepid_balance | 241 | 28 |
| lf_pos_recommend_pattern | 60 | 10 |
| lf_neg_faint_praise | 67 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b9e5caa8f6541464c6de813850e842c8569b0333e8c54a063dbe2fc7f8e8436c | 2bf9f5341a009a22875a0481fcd2d2d04d8d22ab874ba82d7ddc20cb70f3141c |
| results/lf_votes.csv | 2a59cce9c558291203b9824923dd9cb7931e349eb161adf221c26b51f8851bef | 35ff9ea0fdfdd69b5a3507c643e4288c39f0825329e8b09b3a4c4a6418dd3b12 |
| Snorkel/weak_labels.csv | b376075691bfd2496c0853839870af97de32969f71656f48f89398f6afc56fdb | 656f736c390291c26bbb53c5b3bbcfe9a00059db94151515349142a3480efd25 |

</details>
