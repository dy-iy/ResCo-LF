# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 129 | 54 |
| LF 覆盖 | 818 → 817 | 260 → 262 |
| LF 新增 / 丢失覆盖 | 7 / 8 | 3 / 1 |
| 聚合输出 | 810 → 808 | 257 → 260 |
| 新增 / 丢失输出 | 11 / 13 | 5 / 2 |
| 预测变化样本 | 24 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 20 | 6 → 7 |
| 概率变化样本 | 33 | 10 |
| 最大概率差的均值 | 0.010747 | 0.011201 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.82% | 83.44% |
| 全量 Macro-F1 | 89.49% | 90.77% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_debate_net_zero | 28 | 6 |
| lf_fomo_crypto_opportunity_one | 38 | 13 |
| lf_offtopic_banter_no_promo_zero | 6 | 1 |
| lf_platform_service_advice_chain_one | 53 | 32 |
| lf_critique_thread_no_promo_zero | 15 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d9aa4477f92c2fd28ae41990db6ed05c0812d9a3a04e8c2c6febba595df2eb5c | 92b7d198893c6f10788c2bf5036f0654adc521b1dca14cde00f853755a463a43 |
| results/lf_votes.csv | 29afa25271f23b1562cf93b01065341624e6b14692ad177b5aa077792ec7cb2d | d5d710c377334696f2f924beedc2a0714ca7c3a778b2d8bda822881b99f7a6cb |
| simple_vote/weak_labels.csv | 6cea0ecc35113b7df973496b1b9309c7baa5777fdf65802b6b5672a0a123b5e8 | b3dfb8321efd9a440a34bdb3ebbfdd49a4990cd75d464620301cf09fb7322499 |

</details>
