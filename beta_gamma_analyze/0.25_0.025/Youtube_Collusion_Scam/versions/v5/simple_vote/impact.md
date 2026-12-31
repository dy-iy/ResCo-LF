# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 224 | 76 |
| LF 覆盖 | 782 → 827 | 247 → 259 |
| LF 新增 / 丢失覆盖 | 52 / 7 | 12 / 0 |
| 聚合输出 | 775 → 819 | 246 → 257 |
| 新增 / 丢失输出 | 53 / 9 | 12 / 1 |
| 预测变化样本 | 62 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 17 | 5 → 7 |
| 概率变化样本 | 69 | 15 |
| 最大概率差的均值 | 0.026473 | 0.022348 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.90% | 82.14% |
| 全量 Macro-F1 | 88.13% | 89.81% |

验证集：修复 11 · 退化 1 · 新增误标 1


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
| simple_vote/metrics.json | f6834e98b59f57c269218db04185e2dbfa80e82b6c9823374f61ac8b676327e6 | e09bb354e9f1837da68952b30ebfce8b55f4e3d8793adce62577fae759fe990d |
| results/lf_votes.csv | e84e33f487c6749ddb667a8f662fb5b6770cb02d2dac3d3236d7c9bd8cd8ce9b | 4b776aeabdc184cd114ac49be833943ff6afd3b99e9cb5fd3ee3bac1d6dda66f |
| simple_vote/weak_labels.csv | e81d34be080cc5543795ab2757e978c95536a651184da0371dbb9fdb7ed3f4b4 | 0e49a04c95bb745438d09fa8194de9cce47f4728409c50d433c03869ddab67b3 |

</details>
