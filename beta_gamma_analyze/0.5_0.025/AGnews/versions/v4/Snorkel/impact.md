# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8620 | 962 |
| LF 覆盖 | 47323 → 49972 | 5910 → 6219 |
| LF 新增 / 丢失覆盖 | 2649 / 0 | 309 / 0 |
| 聚合输出 | 47323 → 49972 | 5910 → 6219 |
| 新增 / 丢失输出 | 2649 / 0 | 309 / 0 |
| 预测变化样本 | 3170 | 355 |
| 类别翻转 | 521 | 46 |
| 投票未变但聚合预测变化 | 109 | 9 |
| LF 冲突 | 3127 → 3541 | 317 → 373 |
| 概率变化样本 | 49972 | 6219 |
| 最大概率差的均值 | 0.045721 | 0.042476 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.55% | 45.95% |
| 全量 Macro-F1 | 58.18% | 60.43% |

验证集：修复 304 · 退化 16 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_digital_media_science | 3961 | 466 |
| lf_biz_corporate_leadership_regulatory | 904 | 126 |
| lf_world_iraq_attack_casualty | 1150 | 98 |
| lf_biz_market_metrics | 1927 | 176 |
| lf_biz_trade_macro_indicators | 830 | 112 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9904b4f8097e2e4c296be17bda85b2481bb1fa4fe66b7904757765f487b3e4bd | d1eef50ded29bbe7681fe0d3a6770f519de9695369f80b7c0c608bbc3016cbb6 |
| results/lf_votes.csv | b880772f043300f2e92de169c3e5a8372ec14b236d5f49d1f7160479d2628ed3 | 8a8702a6b5bf803baa35a0d39a41f0f63c5b4b9eb80eed72a9979c346cf773d3 |
| Snorkel/weak_labels.csv | 3126ba2dce1145ca77055b225af2da168537bd97eeb17113a6586a8737dfda49 | 23d95bf4f8ef2c1410ac303375d59d4ebac235fd702f036442c7c23b7a4c572a |

</details>
