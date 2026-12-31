# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 372 | 126 |
| LF 覆盖 | 729 → 782 | 237 → 247 |
| LF 新增 / 丢失覆盖 | 72 / 19 | 15 / 5 |
| 聚合输出 | 720 → 775 | 234 → 246 |
| 新增 / 丢失输出 | 77 / 22 | 18 / 6 |
| 预测变化样本 | 102 | 24 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 11 | 9 → 5 |
| 概率变化样本 | 113 | 29 |
| 最大概率差的均值 | 0.043644 | 0.040855 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.35% | 78.90% |
| 全量 Macro-F1 | 84.97% | 88.13% |

验证集：修复 18 · 退化 4 · 新增误标 0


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
| simple_vote/metrics.json | 2d76810a0cec9b0dea14365643e087ec1adbf97c7d3eed5cb3e5cb05c08b0d1d | f6834e98b59f57c269218db04185e2dbfa80e82b6c9823374f61ac8b676327e6 |
| results/lf_votes.csv | 660bdedce72ed46fbf1c51b1fafe70c8df7b8669602476d59c47ca870a032944 | e84e33f487c6749ddb667a8f662fb5b6770cb02d2dac3d3236d7c9bd8cd8ce9b |
| simple_vote/weak_labels.csv | 1a7dbedc7ae3e31d50b61231b415d804c8a51b945897fa1a95b1a52ee3c05b89 | e81d34be080cc5543795ab2757e978c95536a651184da0371dbb9fdb7ed3f4b4 |

</details>
