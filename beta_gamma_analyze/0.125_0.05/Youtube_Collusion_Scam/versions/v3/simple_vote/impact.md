# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 490 | 156 |
| LF 覆盖 | 556 → 699 | 183 → 225 |
| LF 新增 / 丢失覆盖 | 153 / 10 | 45 / 3 |
| 聚合输出 | 554 → 698 | 182 → 224 |
| 新增 / 丢失输出 | 155 / 11 | 46 / 4 |
| 预测变化样本 | 171 | 50 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 3 | 2 → 2 |
| 概率变化样本 | 173 | 51 |
| 最大概率差的均值 | 0.070223 | 0.081439 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 72.08% |
| 全量 Macro-F1 | 73.21% | 83.94% |

验证集：修复 45 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 28 | 8 |
| lf_trading_promo_net_lexicon | 255 | 81 |
| lf_multispeaker_discussion_no_promo | 152 | 49 |
| lf_platform_seek_service_reply | 156 | 59 |
| lf_crypto_topic_no_promo | 63 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | 0e5482969850d1ec70b678e525724530d319b70ec00aaefd587425b1ea11d256 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | bbf5fd6f5a439e22caf58fc81c905ba6327156e4d5665c0c4d723b4962e07d8b |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 55041d6ee818d8f40cd324a302ee63adc712e0fb18651e87be3c5c8dcb0b111d |

</details>
