# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 889 | 106 |
| LF 覆盖 | 2603 → 2813 | 298 → 327 |
| LF 新增 / 丢失覆盖 | 215 / 5 | 31 / 2 |
| 聚合输出 | 2603 → 2813 | 298 → 327 |
| 新增 / 丢失输出 | 215 / 5 | 31 / 2 |
| 预测变化样本 | 224 | 33 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 21 | 2 → 1 |
| 概率变化样本 | 1219 | 157 |
| 最大概率差的均值 | 0.033393 | 0.043346 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.80% | 65.00% |
| 全量 Macro-F1 | 80.79% | 85.75% |

验证集：修复 31 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_media_promo_spam | 20 | 7 |
| lf_spam_premium_call_pattern | 298 | 32 |
| lf_casual_reaction_ham | 336 | 43 |
| lf_spam_adult_invite_combo | 46 | 4 |
| lf_personal_query_ham | 240 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 34b172f898f48d8f46e9201c84e7bea27ec0da442bf04b776b7da65994883c7a | 7454fcd76eb15cbacccd5e9866d4119bd92a1836920357d5426c7f20640f29f9 |
| results/lf_votes.csv | 2c3a7d2f990da214ed6ad21fb968b1563ffa283d363bd45cdc8d169a5eea0ea3 | 9eb534d16ec252447e42005c8edba8a4d1a15bef8e8f04d58818bdfd4338ebfc |
| Snorkel/weak_labels.csv | 9fbeb2ef0b760ec30f79a12113188599c8cd22f097744aa5d0304571f5d3ba9f | a250d5ccee0c014b836edbb01c2ddfd7f2a65778815b0eb6c0cbd13c88c8767a |

</details>
