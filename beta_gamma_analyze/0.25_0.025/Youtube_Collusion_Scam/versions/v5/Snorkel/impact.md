# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 224 | 76 |
| LF 覆盖 | 782 → 827 | 247 → 259 |
| LF 新增 / 丢失覆盖 | 52 / 7 | 12 / 0 |
| 聚合输出 | 782 → 827 | 247 → 259 |
| 新增 / 丢失输出 | 52 / 7 | 12 / 0 |
| 预测变化样本 | 60 | 12 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 11 → 17 | 5 → 7 |
| 概率变化样本 | 425 | 137 |
| 最大概率差的均值 | 0.022781 | 0.020133 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.22% | 82.79% |
| 全量 Macro-F1 | 88.34% | 90.24% |

验证集：修复 11 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_no_collusion_banter_joke_thread | 140 | 49 |
| lf_no_collusion_crypto_skeptic_debate | 37 | 24 |
| lf_no_collusion_price_target_cycle_lex | 49 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 92717f9748af0696b407814e5d4bc77722f622b8c8d9f1dc82f465bc6ba94f83 | 3749cabe886ea536a92ba0db529dc90b0818ad396082f37b4fab931dd3e26a27 |
| results/lf_votes.csv | e84e33f487c6749ddb667a8f662fb5b6770cb02d2dac3d3236d7c9bd8cd8ce9b | 4b776aeabdc184cd114ac49be833943ff6afd3b99e9cb5fd3ee3bac1d6dda66f |
| Snorkel/weak_labels.csv | d0609e8cf0ec3e08431848893cd072314eea8129514cc991a621a560943a1873 | 54d8c6c0e0f108b9f3040866be8f9f039273137631e83bef21ec29ef05892ab0 |

</details>
