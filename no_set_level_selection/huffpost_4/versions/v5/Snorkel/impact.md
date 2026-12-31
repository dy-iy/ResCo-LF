# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 693 | 98 |
| LF 覆盖 | 5783 → 5952 | 859 → 885 |
| LF 新增 / 丢失覆盖 | 192 / 23 | 30 / 4 |
| 聚合输出 | 5783 → 5952 | 859 → 885 |
| 新增 / 丢失输出 | 192 / 23 | 30 / 4 |
| 预测变化样本 | 252 | 41 |
| 类别翻转 | 37 | 7 |
| 投票未变但聚合预测变化 | 3 | 2 |
| LF 冲突 | 304 → 294 | 37 → 37 |
| 概率变化样本 | 5899 | 883 |
| 最大概率差的均值 | 0.022040 | 0.021903 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.22% | 42.46% |
| 全量 Macro-F1 | 56.86% | 58.04% |

验证集：修复 28 · 退化 5 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_workplace_lex | 105 | 16 |
| lf_scitech_study_effect_pattern | 234 | 29 |
| lf_world_casualty_disaster_lex | 105 | 16 |
| lf_biz_economy_trade_lex | 95 | 17 |
| lf_biz_market_consumer_struct | 176 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bd0931242895f798027f20964ab8f0a1da6c1afa11b81ff31963c6184fbafda2 | f09ad7448b666e0d5f60665b117b0c6f096293dab3970c484eacc22ca5b551c9 |
| results/lf_votes.csv | 4e5fe9e3d7888f27ac5b679bfb4d7f88ff36e54d510a9e181fff2743e490a591 | bfcbaf0ea30758b6c28bb074dfd8314fb11f8a877c89e6c7501e6766d99898f8 |
| Snorkel/weak_labels.csv | 3056bbf3f2917e9e3982470e9e7eddfb766d8513d1d8804bced4d546358b5272 | 9d1c3245294b166d180cccc64cbf225275a55cc214080417db58dc8fe6d2cd58 |

</details>
