# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8620 | 962 |
| LF 覆盖 | 47323 → 49972 | 5910 → 6219 |
| LF 新增 / 丢失覆盖 | 2649 / 0 | 309 / 0 |
| 聚合输出 | 45108 → 47770 | 5660 → 5959 |
| 新增 / 丢失输出 | 3047 / 385 | 339 / 40 |
| 预测变化样本 | 3434 | 379 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3127 → 3541 | 317 → 373 |
| 概率变化样本 | 3732 | 411 |
| 最大概率差的均值 | 0.023651 | 0.021811 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.26% | 44.68% |
| 全量 Macro-F1 | 57.25% | 59.65% |

验证集：修复 305 · 退化 14 · 新增误标 34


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
| simple_vote/metrics.json | 97a6219594accdd685ae63e48dede2125030b1d47181ee37707049d71713d476 | aa967ff5c819bb87d8640de501470086bdf38ae41f6d529955b92c4d03922f5c |
| results/lf_votes.csv | b880772f043300f2e92de169c3e5a8372ec14b236d5f49d1f7160479d2628ed3 | 8a8702a6b5bf803baa35a0d39a41f0f63c5b4b9eb80eed72a9979c346cf773d3 |
| simple_vote/weak_labels.csv | cd3ac310ee6be9f620553c22a4410772d524574474c616ae197ce238903893b7 | 215b5c29899d76eeb4c257c93978b6ae32e2b1d2d91ee35145c3fd30130c9946 |

</details>
