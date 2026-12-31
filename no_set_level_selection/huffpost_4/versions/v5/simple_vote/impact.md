# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 693 | 98 |
| LF 覆盖 | 5783 → 5952 | 859 → 885 |
| LF 新增 / 丢失覆盖 | 192 / 23 | 30 / 4 |
| 聚合输出 | 5583 → 5756 | 832 → 861 |
| 新增 / 丢失输出 | 222 / 49 | 34 / 5 |
| 预测变化样本 | 271 | 39 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 304 → 294 | 37 → 37 |
| 概率变化样本 | 293 | 41 |
| 最大概率差的均值 | 0.014314 | 0.015208 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.53% | 41.92% |
| 全量 Macro-F1 | 56.47% | 57.84% |

验证集：修复 28 · 退化 2 · 新增误标 6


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
| simple_vote/metrics.json | ad4b644ce721aa141cf7879f724850b6bab301da5e179f398e245d752f9c4e62 | d737a15d963a1cecffd74e6a0d52073f5dc222ceca4780b06003e4f343ecd101 |
| results/lf_votes.csv | 4e5fe9e3d7888f27ac5b679bfb4d7f88ff36e54d510a9e181fff2743e490a591 | bfcbaf0ea30758b6c28bb074dfd8314fb11f8a877c89e6c7501e6766d99898f8 |
| simple_vote/weak_labels.csv | 54c74e5f0e066de12673ffabfab272e86731303a29c31a949a6770aba31ce8b6 | bfc58af851757df2d00411c7a504215b2a7308f58cf674a54d92ac3b606f64f7 |

</details>
