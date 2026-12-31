# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20208 | 2552 |
| LF 覆盖 | 35474 → 46775 | 4147 → 5764 |
| LF 新增 / 丢失覆盖 | 11301 / 0 | 1617 / 0 |
| 聚合输出 | 34261 → 45083 | 4013 → 5572 |
| 新增 / 丢失输出 | 11468 / 646 | 1633 / 74 |
| 预测变化样本 | 12114 | 1707 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 2620 | 155 → 252 |
| 概率变化样本 | 12710 | 1740 |
| 最大概率差的均值 | 0.092465 | 0.104606 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 41.87% |
| 全量 Macro-F1 | 44.33% | 56.95% |

验证集：修复 1481 · 退化 30 · 新增误标 152


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_game_recap | 3280 | 645 |
| lf_tech_product_internet | 8980 | 982 |
| lf_world_disaster_conflict | 4659 | 464 |
| lf_biz_retail_consumer | 1070 | 224 |
| lf_biz_finance_distress | 2806 | 274 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | b07511346f59f0ac268434337f66d073567194e0d2009bcccfdd814ca35e0617 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 37f12d0a1870a5d2d99640aac648a45ba9ca4ad21761ced46ca25e959af27599 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | ffc886ec9f26add64fe6cbc879fa766a9f8a11bd33286552f0333d9babf8c176 |

</details>
