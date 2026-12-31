# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 372 | 126 |
| LF 覆盖 | 729 → 782 | 237 → 247 |
| LF 新增 / 丢失覆盖 | 72 / 19 | 15 / 5 |
| 聚合输出 | 729 → 782 | 237 → 247 |
| 新增 / 丢失输出 | 72 / 19 | 15 / 5 |
| 预测变化样本 | 98 | 21 |
| 类别翻转 | 7 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 22 → 11 | 9 → 5 |
| 概率变化样本 | 533 | 163 |
| 最大概率差的均值 | 0.043164 | 0.042502 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.00% | 79.22% |
| 全量 Macro-F1 | 85.25% | 88.34% |

验证集：修复 16 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 159 | 52 |
| lf_no_collusion_analytical_market_net | 25 | 16 |
| lf_collusion_expert_shill_chorus | 152 | 51 |
| lf_no_collusion_crypto_portfolio_lex | 54 | 20 |
| lf_collusion_promo_handle_contact_chain | 16 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c83dae95631e8c84f30fe625b89d4190a828219a476ee6028a9429e9f0d02dea | 92717f9748af0696b407814e5d4bc77722f622b8c8d9f1dc82f465bc6ba94f83 |
| results/lf_votes.csv | 660bdedce72ed46fbf1c51b1fafe70c8df7b8669602476d59c47ca870a032944 | e84e33f487c6749ddb667a8f662fb5b6770cb02d2dac3d3236d7c9bd8cd8ce9b |
| Snorkel/weak_labels.csv | 16a6f1e026ebf81f06204eb2bf30ed8ad322b4f6217794deac8721228a816f53 | d0609e8cf0ec3e08431848893cd072314eea8129514cc991a621a560943a1873 |

</details>
