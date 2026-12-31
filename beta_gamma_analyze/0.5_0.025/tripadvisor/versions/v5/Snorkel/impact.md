# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2377 | 374 |
| LF 覆盖 | 10938 → 10317 | 1578 → 1492 |
| LF 新增 / 丢失覆盖 | 106 / 727 | 19 / 105 |
| 聚合输出 | 10938 → 10317 | 1578 → 1492 |
| 新增 / 丢失输出 | 106 / 727 | 19 / 105 |
| 预测变化样本 | 1041 | 163 |
| 类别翻转 | 208 | 39 |
| 投票未变但聚合预测变化 | 12 | 2 |
| LF 冲突 | 684 → 525 | 116 → 76 |
| 概率变化样本 | 6560 | 980 |
| 最大概率差的均值 | 0.034550 | 0.040486 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.26% | 76.39% |
| 全量 Macro-F1 | 80.90% | 80.00% |

验证集：修复 28 · 退化 117 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 1418 | 219 |
| lf_neg_negation_signals | 228 | 39 |
| lf_neg_disappointment_net | 492 | 85 |
| lf_neg_service_attitude_pat | 592 | 87 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 596ef98cb45f96514669ea810c8c9dca4fa4671a358c8f79ad5f55b498a4e6f8 | 8d556dec5d202b501b61f55b1e5caaf30f2b073e7d0c8ab1041d88fe00636ebf |
| results/lf_votes.csv | 42f80cd9d16373e1399113a006d0d836f8a70972238af1b6d476918840f0d843 | 224850d9d8903f8612f52f9e42b2a5f5b74cf12d1653081739c818da9ec12985 |
| Snorkel/weak_labels.csv | ebbb02ca0d2d828535f243a360459514f9a6ee13dded0fc87ecb82d01c9b2dd1 | 61d8ce8e2484e5ee2c2d8fbb0534bf362d3139adbe69e66dc7f3d38aaaffc7ec |

</details>
