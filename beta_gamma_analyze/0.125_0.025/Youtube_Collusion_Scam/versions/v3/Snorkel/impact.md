# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 419 | 142 |
| LF 覆盖 | 556 → 671 | 183 → 232 |
| LF 新增 / 丢失覆盖 | 146 / 31 | 53 / 4 |
| 聚合输出 | 556 → 671 | 183 → 232 |
| 新增 / 丢失输出 | 146 / 31 | 53 / 4 |
| 预测变化样本 | 180 | 57 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 16 | 2 → 9 |
| 概率变化样本 | 500 | 168 |
| 最大概率差的均值 | 0.050628 | 0.068827 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 74.35% |
| 全量 Macro-F1 | 73.46% | 85.15% |

验证集：修复 51 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_crypto_market_banter | 32 | 10 |
| lf_discussion_banter_lexicon | 231 | 90 |
| lf_generic_trading_hype_chorus | 91 | 35 |
| lf_help_seeking_platform_advice_chain | 71 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | ffd40266f00e7b0deab44346ca0fda02c184ad63f4950bd6b63dcc057f06e484 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | d1c82d26ff2ba34148cbad09f29cf58344c808d9f8c7fd656500d28587802c93 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | 99a5d6aa0a4edf5e19ea4f4db0e23c0151197608b1d57b6e6aa384f8e3c75c4d |

</details>
