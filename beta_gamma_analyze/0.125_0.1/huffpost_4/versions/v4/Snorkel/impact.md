# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1907 | 275 |
| LF 覆盖 | 5073 → 5706 | 727 → 827 |
| LF 新增 / 丢失覆盖 | 661 / 28 | 101 / 1 |
| 聚合输出 | 5073 → 5706 | 727 → 827 |
| 新增 / 丢失输出 | 661 / 28 | 101 / 1 |
| 预测变化样本 | 763 | 112 |
| 类别翻转 | 74 | 10 |
| 投票未变但聚合预测变化 | 14 | 0 |
| LF 冲突 | 195 → 283 | 20 → 35 |
| 概率变化样本 | 5734 | 828 |
| 最大概率差的均值 | 0.081988 | 0.081389 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.59% | 40.10% |
| 全量 Macro-F1 | 50.90% | 55.29% |

验证集：修复 90 · 退化 6 · 新增误标 21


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
| Snorkel/metrics.json | cce607b283adc822c6d34ab415f889e7ac152497daeafb73603634a0f6d6d8b6 | 61018ff238e6cdeca8389a56db660a5109fb9c30b398fbe5cbe18e81302f5565 |
| results/lf_votes.csv | e16cdad1480b3831c3f2de0dcad2ab6d606e39dda86c9cbb7211b6f34ce150bc | f722615841e7713fb38a798112f46232920e8021c08b778a09c691d921a6df70 |
| Snorkel/weak_labels.csv | b8fdd3cd6b0361bd75d82e6fbb0f08777a8c220d2d4652ed31fc05aeef17a7ee | 12fa1142145e4dc93e6ea302b5e4ef8e1a901609b40a1769ccaf2e32c0e79f9c |

</details>
