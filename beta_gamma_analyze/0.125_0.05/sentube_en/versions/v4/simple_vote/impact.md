# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3948 | 456 |
| LF 覆盖 | 3784 → 6190 | 596 → 846 |
| LF 新增 / 丢失覆盖 | 2406 / 0 | 250 / 0 |
| 聚合输出 | 3779 → 6175 | 596 → 845 |
| 新增 / 丢失输出 | 2401 / 5 | 250 / 1 |
| 预测变化样本 | 2406 | 251 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 25 | 0 → 1 |
| 概率变化样本 | 2408 | 251 |
| 最大概率差的均值 | 0.106322 | 0.078340 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.20% | 52.56% |
| 全量 Macro-F1 | 70.53% | 78.59% |

验证集：修复 247 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_engagement_net_polarity | 3553 | 397 |
| lf_google_search_pitch | 29 | 7 |
| lf_enthusiastic_desire | 484 | 46 |
| lf_device_brand_comparison | 345 | 50 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6f72ee15b7c69e3255328024df9ad80c12615cfdd559a221327d7be76e27c5d2 | 720a62f033a9701f0cd6c59836747d266e2163f37eef08174db3c2823355b89c |
| results/lf_votes.csv | 43cb8af735774616a0127fb3ffd63d2dba5e3334e36aa14e74461551caee3a80 | 4931b0371c0bf35fc7a8fbb9abe0fcdcb6e1a19fa01e156cd9b59f55e0a31cf3 |
| simple_vote/weak_labels.csv | a1585dc13e699c5a2ab0a28694a14243b98978e5b747eb4cbbbe82be57a7ce28 | e07bc1b60a743e96952e81dd4bb086167f1a220befe144a5f8a1dcaf685e5cf0 |

</details>
