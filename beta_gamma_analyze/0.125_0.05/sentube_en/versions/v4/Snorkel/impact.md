# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3948 | 456 |
| LF 覆盖 | 3784 → 6190 | 596 → 846 |
| LF 新增 / 丢失覆盖 | 2406 / 0 | 250 / 0 |
| 聚合输出 | 3784 → 6190 | 596 → 846 |
| 新增 / 丢失输出 | 2406 / 0 | 250 / 0 |
| 预测变化样本 | 2420 | 250 |
| 类别翻转 | 14 | 0 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 12 → 25 | 0 → 1 |
| 概率变化样本 | 5726 | 804 |
| 最大概率差的均值 | 0.006331 | 0.004800 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.08% | 51.50% |
| 全量 Macro-F1 | 44.40% | 51.90% |

验证集：修复 247 · 退化 0 · 新增误标 3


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
| Snorkel/metrics.json | 20ffbab6ca659b376746dea399ec471824ae33e8801159ee933b877a66c9b715 | f1235d3bc66fbadd70d2a48953a424c41851f9f430177619b4845720ca1acfd7 |
| results/lf_votes.csv | 43cb8af735774616a0127fb3ffd63d2dba5e3334e36aa14e74461551caee3a80 | 4931b0371c0bf35fc7a8fbb9abe0fcdcb6e1a19fa01e156cd9b59f55e0a31cf3 |
| Snorkel/weak_labels.csv | 3d7fa2cb5d856a5f880ca13d822ab8a2e5b16507019e57de17aea6263eae4d21 | 73f718c2f5191450d1e696b2cd8a73c8050d724996dc55169cc251995f8de568 |

</details>
