# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1907 | 275 |
| LF 覆盖 | 5073 → 5706 | 727 → 827 |
| LF 新增 / 丢失覆盖 | 661 / 28 | 101 / 1 |
| 聚合输出 | 4921 → 5545 | 711 → 811 |
| 新增 / 丢失输出 | 699 / 75 | 108 / 8 |
| 预测变化样本 | 783 | 118 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 195 → 283 | 20 → 35 |
| 概率变化样本 | 834 | 128 |
| 最大概率差的均值 | 0.042794 | 0.045715 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.05% | 39.83% |
| 全量 Macro-F1 | 50.48% | 55.26% |

验证集：修复 94 · 退化 5 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 121 | 19 |
| lf_business_opinion_long_lex | 595 | 82 |
| lf_scitech_platform_culture_lex | 539 | 74 |
| lf_world_casualty_auth_pattern | 200 | 38 |
| lf_business_consumer_prices_lex | 937 | 138 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7ff4681a737759836193f5f68f370b74ab338fba1809b2fd79c3188bcd9a8f87 | 82185e1a2296e8ca2ebfecbc705aaedb7625aeefda16036323bdcd6fc5c85cf5 |
| results/lf_votes.csv | e16cdad1480b3831c3f2de0dcad2ab6d606e39dda86c9cbb7211b6f34ce150bc | f722615841e7713fb38a798112f46232920e8021c08b778a09c691d921a6df70 |
| simple_vote/weak_labels.csv | 6703e9b6454ff7cb976a450493c20ec65026b23de82533e9576db8a78a2f363c | f6859f5467c87a62e786ea595fe875f53d92d5c4548f48c66c1207c77a118489 |

</details>
