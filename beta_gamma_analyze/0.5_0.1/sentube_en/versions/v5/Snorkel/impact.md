# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 151 | 39 |
| LF 覆盖 | 4979 → 5019 | 720 → 736 |
| LF 新增 / 丢失覆盖 | 43 / 3 | 17 / 1 |
| 聚合输出 | 4979 → 5019 | 720 → 736 |
| 新增 / 丢失输出 | 43 / 3 | 17 / 1 |
| 预测变化样本 | 50 | 18 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 25 | 1 → 0 |
| 概率变化样本 | 720 | 122 |
| 最大概率差的均值 | 0.000630 | 0.000648 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.88% | 44.76% |
| 全量 Macro-F1 | 55.95% | 56.34% |

验证集：修复 15 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_price_purchase_spam | 33 | 3 |
| lf_video_production_critique | 65 | 20 |
| lf_media_identification_query | 46 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b7dbacb6a6e341f9954c41a93292ab38f2571caba6fc572fef15ae94e747297d | e1aae61c5c3fde433b6cb68172882aace3371f9b144da8e398ec60b3c9751857 |
| results/lf_votes.csv | bc3b5b31e91034f931a42114853df6a36f59d4460a2a7a17accc086d46aee7e4 | 2f584acd4fe089f4547ad867cf9b44c5fc6641fdffeb3f1dcfcc699314a6b24c |
| Snorkel/weak_labels.csv | 24c5ab4c7255ad902f165c51266a300f9b344ad7d5a0105e2afcc12b70868529 | db3f7e53e8eba46c8c58bb4fbdd6372b3e9147d527eb1cd4745d0a4349163475 |

</details>
