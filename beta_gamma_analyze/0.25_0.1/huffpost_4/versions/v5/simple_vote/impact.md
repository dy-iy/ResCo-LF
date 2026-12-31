# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1412 | 197 |
| LF 覆盖 | 6209 → 6536 | 873 → 920 |
| LF 新增 / 丢失覆盖 | 327 / 0 | 47 / 0 |
| 聚合输出 | 5933 → 6220 | 837 → 878 |
| 新增 / 丢失输出 | 371 / 84 | 50 / 9 |
| 预测变化样本 | 456 | 59 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 419 → 510 | 60 → 69 |
| 概率变化样本 | 503 | 64 |
| 最大概率差的均值 | 0.022798 | 0.021489 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.83% | 41.65% |
| 全量 Macro-F1 | 54.99% | 56.64% |

验证集：修复 40 · 退化 6 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geo_incident_lex | 346 | 47 |
| lf_scitech_natural_discovery_lex | 342 | 46 |
| lf_business_market_industry_lex | 377 | 46 |
| lf_business_consumer_money_lex | 246 | 32 |
| lf_business_legal_labor_lex | 167 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 240b0a270276b5d16a4afb4967420ef52d45d0b15f41a6e44e0a4ecfb8350659 | 731f04cf3e13073b8384f91b53ed878b4311a6bfcf370447f9e7cad2712fe33b |
| results/lf_votes.csv | 590965f0ebaae488aff320b687729e21b33a85bfcd47bb7b7c2a1624f25f30d3 | 432d5818667e50f2cecf3d33c99d6319f325f936830d2375614f28cba9067560 |
| simple_vote/weak_labels.csv | e6904e9334cfcde80f21ac17176c1ccf35231cd9dd1b88a0abf0f29f4547b3d6 | 66311770fb2a86c5050b765b712a68fd2e1944de7b46fc9177058d3f63215deb |

</details>
