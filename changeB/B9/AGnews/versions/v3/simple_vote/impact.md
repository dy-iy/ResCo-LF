# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14923 | 1641 |
| LF 覆盖 | 35852 → 40509 | 4170 → 4826 |
| LF 新增 / 丢失覆盖 | 5926 / 1269 | 790 / 134 |
| 聚合输出 | 34655 → 39530 | 4038 → 4726 |
| 新增 / 丢失输出 | 6571 / 1696 | 857 / 169 |
| 预测变化样本 | 8408 | 1047 |
| 类别翻转 | 141 | 21 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1536 → 1655 | 159 → 162 |
| 概率变化样本 | 8756 | 1083 |
| 最大概率差的均值 | 0.062753 | 0.063189 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.02% | 35.84% |
| 全量 Macro-F1 | 44.65% | 51.38% |

验证集：修复 799 · 退化 100 · 新增误标 79


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_science | 211 | 38 |
| lf_business_corporate_action | 3684 | 376 |
| lf_sports_scoreline_hint | 1775 | 340 |
| lf_scitech_gadget_hardware | 3461 | 393 |
| lf_biz_market_metrics | 5720 | 468 |
| lf_biz_trade_merger_lex | 1393 | 190 |
| lf_biz_deal_announcement | 2229 | 250 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ffa117eaff0ef9f7216309abddb40dc1e6ec25bc45cac8e13a6ae470a580fe49 | 3a79894c6168f4a2ac25556c60e1c1874798a9b887288f6b1306886919e2ba62 |
| results/lf_votes.csv | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba | a492d6401b1b47752ba033a8c866ad2fc33e990fee1dc8164f98528e2e9fcab9 |
| simple_vote/weak_labels.csv | d7c0601f8831570f9bdb64b7ea6a10013d8ae9306ddffdb224a121554ab0f336 | ab9773b9adf4ca70defaff82ac2c64b187b31bfa5f99e0400cb859f7e300b93b |

</details>
