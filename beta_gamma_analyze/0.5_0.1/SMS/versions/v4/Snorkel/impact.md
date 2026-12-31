# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1143 | 129 |
| LF 覆盖 | 2029 → 2603 | 242 → 298 |
| LF 新增 / 丢失覆盖 | 574 / 0 | 56 / 0 |
| 聚合输出 | 2029 → 2603 | 242 → 298 |
| 新增 / 丢失输出 | 574 / 0 | 56 / 0 |
| 预测变化样本 | 837 | 87 |
| 类别翻转 | 263 | 31 |
| 投票未变但聚合预测变化 | 241 | 29 |
| LF 冲突 | 15 → 18 | 1 → 2 |
| 概率变化样本 | 2150 | 244 |
| 最大概率差的均值 | 0.024395 | 0.024212 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.80% | 58.80% |
| 全量 Macro-F1 | 55.30% | 80.79% |

验证集：修复 85 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_warm_social_ham | 755 | 71 |
| lf_textspeak_warm_ham | 412 | 50 |
| lf_informal_future_ham | 107 | 18 |
| lf_media_promo_spam | 67 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 47d0852aa56a80a572aa302ddc2681b2148699956c82a2e26f21d5901b922e69 | 34b172f898f48d8f46e9201c84e7bea27ec0da442bf04b776b7da65994883c7a |
| results/lf_votes.csv | b7278ab9e71dcecc4e8fc1257aff35772f09b532c55c42a89ee77b2e3a29131e | 2c3a7d2f990da214ed6ad21fb968b1563ffa283d363bd45cdc8d169a5eea0ea3 |
| Snorkel/weak_labels.csv | 113cefa2e0a01f4a70a1dcffc87e2a40d86f48ce58eba3384afde3e26875a9d1 | 9fbeb2ef0b760ec30f79a12113188599c8cd22f097744aa5d0304571f5d3ba9f |

</details>
