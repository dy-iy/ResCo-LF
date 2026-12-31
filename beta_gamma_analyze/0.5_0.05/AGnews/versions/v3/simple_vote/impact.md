# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 11415 | 1560 |
| LF 覆盖 | 35474 → 42254 | 4147 → 5180 |
| LF 新增 / 丢失覆盖 | 6780 / 0 | 1033 / 0 |
| 聚合输出 | 34261 → 40631 | 4013 → 4991 |
| 新增 / 丢失输出 | 6936 / 566 | 1038 / 60 |
| 预测变化样本 | 7510 | 1098 |
| 类别翻转 | 8 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 2242 | 155 → 246 |
| 概率变化样本 | 7787 | 1139 |
| 最大概率差的均值 | 0.056360 | 0.067186 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 37.28% |
| 全量 Macro-F1 | 44.33% | 52.63% |

验证集：修复 926 · 退化 26 · 新增误标 112


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_gadgets_formats | 5134 | 640 |
| lf_sports_personnel | 2890 | 446 |
| lf_business_retail_consumer | 1494 | 273 |
| lf_business_deal_capital | 1846 | 203 |
| lf_business_market_move | 386 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | fdf08e9be352667e51667d3b13719bbef3ec1735bcfac612f3bd59efc24f21d9 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | ee73fdf57b031b2b60d3fb51d16222fb98e90c1fbbffe92a904bf86196bc5d89 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | c18059b6cdf9aa305d2a70b5fa5d3d319c14bc088f8e2ac353115c7cf5955549 |

</details>
