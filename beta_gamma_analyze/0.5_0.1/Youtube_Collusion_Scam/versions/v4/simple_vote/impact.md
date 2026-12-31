# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 336 | 124 |
| LF 覆盖 | 701 → 818 | 227 → 260 |
| LF 新增 / 丢失覆盖 | 117 / 0 | 33 / 0 |
| 聚合输出 | 698 → 810 | 226 → 257 |
| 新增 / 丢失输出 | 119 / 7 | 33 / 2 |
| 预测变化样本 | 126 | 35 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 22 | 2 → 6 |
| 概率变化样本 | 134 | 38 |
| 最大概率差的均值 | 0.050929 | 0.058550 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.40% | 81.82% |
| 全量 Macro-F1 | 84.03% | 89.49% |

验证集：修复 31 · 退化 2 · 新增误标 2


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
| simple_vote/metrics.json | a342193a8b6c971785daf4695ffbdcac5f9297a000659b2c9fc35c4ea9ed6952 | d9aa4477f92c2fd28ae41990db6ed05c0812d9a3a04e8c2c6febba595df2eb5c |
| results/lf_votes.csv | 6cf5058911f8a2193ca90b0c9dd54e872dcc010b0f7c6edd53c1d8431b03fe55 | 29afa25271f23b1562cf93b01065341624e6b14692ad177b5aa077792ec7cb2d |
| simple_vote/weak_labels.csv | 1e1b8112c1da2764588a1b77e1157eba69c932a87d72a28076c086632e5b18ca | 6cea0ecc35113b7df973496b1b9309c7baa5777fdf65802b6b5672a0a123b5e8 |

</details>
