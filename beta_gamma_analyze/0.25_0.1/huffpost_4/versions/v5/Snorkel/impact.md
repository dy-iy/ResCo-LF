# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1412 | 197 |
| LF 覆盖 | 6209 → 6536 | 873 → 920 |
| LF 新增 / 丢失覆盖 | 327 / 0 | 47 / 0 |
| 聚合输出 | 6209 → 6536 | 873 → 920 |
| 新增 / 丢失输出 | 327 / 0 | 47 / 0 |
| 预测变化样本 | 498 | 69 |
| 类别翻转 | 171 | 22 |
| 投票未变但聚合预测变化 | 65 | 12 |
| LF 冲突 | 419 → 510 | 60 → 69 |
| 概率变化样本 | 6512 | 918 |
| 最大概率差的均值 | 0.050229 | 0.046559 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.90% | 42.67% |
| 全量 Macro-F1 | 55.67% | 57.10% |

验证集：修复 45 · 退化 12 · 新增误标 21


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
| Snorkel/metrics.json | 45e99a20855f1a900ed696d8c73d3d3d00e2389403ea668576883d3819a2ed2d | fc41963be2a424240dc58a5883672db1d5454ec29b597c8ce7a9754755e37461 |
| results/lf_votes.csv | 590965f0ebaae488aff320b687729e21b33a85bfcd47bb7b7c2a1624f25f30d3 | 432d5818667e50f2cecf3d33c99d6319f325f936830d2375614f28cba9067560 |
| Snorkel/weak_labels.csv | 728c35c5751cfb981a7c3293066f7c0e762a277e1d06adb1317cd6dc6d13fdfb | ebe884bf6052a90ab4e18d607ac477047a707005974f900e977d380f2ad7c92e |

</details>
