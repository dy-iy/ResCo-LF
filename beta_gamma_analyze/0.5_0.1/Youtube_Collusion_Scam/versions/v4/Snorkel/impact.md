# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 336 | 124 |
| LF 覆盖 | 701 → 818 | 227 → 260 |
| LF 新增 / 丢失覆盖 | 117 / 0 | 33 / 0 |
| 聚合输出 | 701 → 818 | 227 → 260 |
| 新增 / 丢失输出 | 117 / 0 | 33 / 0 |
| 预测变化样本 | 121 | 34 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 8 → 22 | 2 → 6 |
| 概率变化样本 | 496 | 156 |
| 最大概率差的均值 | 0.049005 | 0.060306 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.73% | 83.12% |
| 全量 Macro-F1 | 84.24% | 90.48% |

验证集：修复 32 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_debate_net_zero | 260 | 101 |
| lf_altcoin_exchange_talk_zero | 100 | 57 |
| lf_handle_channel_endorse_chain | 44 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2d2bae39fc40ec13b57edb6134175fa11c4b66b504827b8cff52232e6cb7cad6 | 6fe11198c1bf6a7d61ab1004b0c4142c94a522ef1334cb60aecf5638e52c0033 |
| results/lf_votes.csv | 6cf5058911f8a2193ca90b0c9dd54e872dcc010b0f7c6edd53c1d8431b03fe55 | 29afa25271f23b1562cf93b01065341624e6b14692ad177b5aa077792ec7cb2d |
| Snorkel/weak_labels.csv | 68f6b98d4e487b89428cd4adf3f2b494b46927ec5c2733dd8790581ffa1f20d1 | 1f4678a7a19f114e0f7da84859bd0176e2152fd113173c3f9c0a0eb7e96f8516 |

</details>
