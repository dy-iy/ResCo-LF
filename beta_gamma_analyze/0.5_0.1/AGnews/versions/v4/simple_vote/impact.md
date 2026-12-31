# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14910 | 1528 |
| LF 覆盖 | 44345 → 49382 | 5489 → 5978 |
| LF 新增 / 丢失覆盖 | 5696 / 659 | 591 / 102 |
| 聚合输出 | 42687 → 47641 | 5306 → 5787 |
| 新增 / 丢失输出 | 6341 / 1387 | 652 / 171 |
| 预测变化样本 | 7759 | 826 |
| 类别翻转 | 31 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2282 → 2804 | 240 → 295 |
| 概率变化样本 | 8308 | 884 |
| 最大概率差的均值 | 0.056790 | 0.049097 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.67% | 43.98% |
| 全量 Macro-F1 | 54.60% | 59.20% |

验证集：修复 592 · 退化 75 · 新增误标 63


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 980 | 94 |
| lf_biz_bankruptcy_distress | 549 | 91 |
| lf_biz_company_deal_lexicon | 6294 | 598 |
| lf_tech_web_services | 5038 | 524 |
| lf_world_casualty_official | 2423 | 251 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 86c1045413e73fe7564f3cfdd111acab5317eaf31a1f708a7b9cda5be69ac828 | bb0881c44ad91a54c86a44032af60915802540059e09e2cf5def3a3505e56687 |
| results/lf_votes.csv | 8cdb409edc4d747909f17618c4516e382461254539c9f2863e9356f2428037d1 | 8e246a95053288dc9453734c664edca93d5addf92bbdff38767370bbf7e12530 |
| simple_vote/weak_labels.csv | 327e05b55094b22ca2d941b351ad25f6daa10e4a37b26b861caac9cb887f4599 | 104b323d3ffdc66a30f2de4bb0fda7d03a3c6260e21a0e3712a012e51dfc1d5b |

</details>
